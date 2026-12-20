import UIKit
import WebKit
import SafariServices

/// Visar Yatzy Mentor (index.html som följer med appen) i en WKWebView.
/// Sidan laddas från mentor21://app/ så att den har ett eget ursprung: localStorage sparas
/// och spelservern (Spela med kompis) känner igen appen.
final class WebViewController: UIViewController, WKScriptMessageHandler, WKNavigationDelegate, WKUIDelegate {
    static let scheme = "mentor21"
    static let startURL = URL(string: "mentor21://app/index.html")!
    static let site = "https://21mentor.com"

    private var web: WKWebView!
    private let store = Store()
    private let background = UIColor(red: 122 / 255, green: 20 / 255, blue: 27 / 255, alpha: 1)

    override var preferredStatusBarStyle: UIStatusBarStyle { .lightContent }

    override func loadView() {
        let config = WKWebViewConfiguration()
        let content = WKUserContentController()
        content.add(WeakMessageHandler(self), name: "c21")
        // Dela-knappar: om navigator.share saknas i vyn används iOS dela-meny via appen (text och länk, inte filer).
        let sharePolyfill = """
        if(!navigator.share){navigator.share=function(d){return new Promise(function(ok){window.__c21ShareDone=ok;\
        window.webkit.messageHandlers.c21.postMessage({cmd:'share',title:(d&&d.title)||'',text:(d&&d.text)||'',url:(d&&d.url)||''})})};\
        navigator.canShare=function(d){return !(d&&d.files&&d.files.length)}}
        """
        content.addUserScript(WKUserScript(source: sharePolyfill, injectionTime: .atDocumentStart, forMainFrameOnly: true))
        config.userContentController = content
        config.allowsInlineMediaPlayback = true
        config.mediaTypesRequiringUserActionForPlayback = []
        config.setURLSchemeHandler(BundleSchemeHandler(), forURLScheme: WebViewController.scheme)

        web = WKWebView(frame: .zero, configuration: config)
        web.navigationDelegate = self
        web.uiDelegate = self
        web.isOpaque = false
        web.backgroundColor = background
        web.scrollView.backgroundColor = background
        web.allowsBackForwardNavigationGestures = false
        view = web
    }

    override func viewDidLoad() {
        super.viewDidLoad()
        store.onOwned = { [weak self] in self?.callJS("c21Native.owned()") }
        web.load(URLRequest(url: WebViewController.startURL))
    }

    // MARK: - Meddelanden från sidan: {cmd: "init" | "buy" | "restore"}

    func userContentController(_ controller: WKUserContentController, didReceive message: WKScriptMessage) {
        guard let body = message.body as? [String: Any], let cmd = body["cmd"] as? String else { return }
        Task { @MainActor in
            switch cmd {
            case "init":
                if let price = await store.load() {
                    callJS("c21Native.price(\(jsString(price)))")
                }
                if await store.owned() {
                    callJS("c21Native.owned()")
                }
            case "buy":
                switch await store.buy() {
                case .owned: callJS("c21Native.owned()")
                case .cancelled: callJS("c21Native.failed('cancel')")
                case .pending: callJS("c21Native.failed('pending')")
                case .failed: callJS("c21Native.failed('error')")
                }
            case "restore":
                let found = await store.restore()
                callJS("c21Native.restored(\(found ? "true" : "false"))")
            case "share":
                share(body)
            default:
                break
            }
        }
    }

    private func share(_ body: [String: Any]) {
        var items: [Any] = []
        let text = [body["title"] as? String, body["text"] as? String]
            .compactMap { $0 }.filter { !$0.isEmpty }.joined(separator: "\n")
        if !text.isEmpty { items.append(text) }
        if let s = body["url"] as? String, let url = URL(string: s), !s.isEmpty { items.append(url) }
        guard !items.isEmpty else {
            web.evaluateJavaScript("window.__c21ShareDone&&__c21ShareDone()", completionHandler: nil)
            return
        }
        let sheet = UIActivityViewController(activityItems: items, applicationActivities: nil)
        sheet.popoverPresentationController?.sourceView = view
        sheet.popoverPresentationController?.sourceRect = CGRect(x: view.bounds.midX, y: view.bounds.midY, width: 1, height: 1)
        sheet.completionWithItemsHandler = { [weak self] _, _, _, _ in
            self?.web.evaluateJavaScript("window.__c21ShareDone&&__c21ShareDone()", completionHandler: nil)
        }
        present(sheet, animated: true)
    }

    private func callJS(_ code: String) {
        web.evaluateJavaScript("if(window.c21Native){\(code)}", completionHandler: nil)
    }

    private func jsString(_ s: String) -> String {
        guard let data = try? JSONEncoder().encode(s), let json = String(data: data, encoding: .utf8) else { return "''" }
        return json
    }

    // MARK: - Länkar

    func webView(_ webView: WKWebView, decidePolicyFor action: WKNavigationAction,
                 decisionHandler: @escaping (WKNavigationActionPolicy) -> Void) {
        guard let url = action.request.url else { return decisionHandler(.allow) }
        if url.scheme == WebViewController.scheme {
            // Själva appen stannar i vyn. Andra sidor (guider, integritetspolicy) finns på webbplatsen.
            let path = url.path
            if path.isEmpty || path == "/" || path == "/index.html" || action.targetFrame?.isMainFrame == false {
                return decisionHandler(.allow)
            }
            openExternally(URL(string: WebViewController.site + path + (url.query.map { "?" + $0 } ?? "")))
            return decisionHandler(.cancel)
        }
        if ["http", "https"].contains(url.scheme ?? "") && action.targetFrame?.isMainFrame != false {
            openExternally(url)
            return decisionHandler(.cancel)
        }
        if ["mailto", "tel", "sms"].contains(url.scheme ?? "") {
            UIApplication.shared.open(url)
            return decisionHandler(.cancel)
        }
        decisionHandler(.allow)
    }

    /// Länkar med target="_blank".
    func webView(_ webView: WKWebView, createWebViewWith configuration: WKWebViewConfiguration,
                 for action: WKNavigationAction, windowFeatures: WKWindowFeatures) -> WKWebView? {
        if let url = action.request.url {
            if url.scheme == WebViewController.scheme {
                openExternally(URL(string: WebViewController.site + url.path))
            } else {
                openExternally(url)
            }
        }
        return nil
    }

    private func openExternally(_ url: URL?) {
        guard let url, ["http", "https"].contains(url.scheme ?? "") else { return }
        let safari = SFSafariViewController(url: url)
        safari.preferredControlTintColor = UIColor(red: 159 / 255, green: 216 / 255, blue: 189 / 255, alpha: 1)
        present(safari, animated: true)
    }

    /// Om webbinnehållet kraschar (t.ex. vid minnesbrist) laddas sidan om.
    func webViewWebContentProcessDidTerminate(_ webView: WKWebView) {
        webView.load(URLRequest(url: WebViewController.startURL))
    }

    // MARK: - alert / confirm / prompt

    func webView(_ webView: WKWebView, runJavaScriptAlertPanelWithMessage message: String,
                 initiatedByFrame frame: WKFrameInfo, completionHandler: @escaping () -> Void) {
        let a = UIAlertController(title: nil, message: message, preferredStyle: .alert)
        a.addAction(UIAlertAction(title: "OK", style: .default) { _ in completionHandler() })
        present(a, animated: true)
    }

    func webView(_ webView: WKWebView, runJavaScriptConfirmPanelWithMessage message: String,
                 initiatedByFrame frame: WKFrameInfo, completionHandler: @escaping (Bool) -> Void) {
        let a = UIAlertController(title: nil, message: message, preferredStyle: .alert)
        a.addAction(UIAlertAction(title: "Cancel", style: .cancel) { _ in completionHandler(false) })
        a.addAction(UIAlertAction(title: "OK", style: .default) { _ in completionHandler(true) })
        present(a, animated: true)
    }

    func webView(_ webView: WKWebView, runJavaScriptTextInputPanelWithPrompt prompt: String, defaultText: String?,
                 initiatedByFrame frame: WKFrameInfo, completionHandler: @escaping (String?) -> Void) {
        let a = UIAlertController(title: nil, message: prompt, preferredStyle: .alert)
        a.addTextField { $0.text = defaultText }
        a.addAction(UIAlertAction(title: "Cancel", style: .cancel) { _ in completionHandler(nil) })
        a.addAction(UIAlertAction(title: "OK", style: .default) { _ in completionHandler(a.textFields?.first?.text) })
        present(a, animated: true)
    }
}

/// Undviker att WKUserContentController håller kvar vykontrollern för alltid.
private final class WeakMessageHandler: NSObject, WKScriptMessageHandler {
    weak var target: WKScriptMessageHandler?
    init(_ target: WKScriptMessageHandler) { self.target = target }
    func userContentController(_ controller: WKUserContentController, didReceive message: WKScriptMessage) {
        target?.userContentController(controller, didReceive: message)
    }
}

/// Serverar filerna i appens web-mapp under mentor21://app/.
private final class BundleSchemeHandler: NSObject, WKURLSchemeHandler {
    private let root: URL? = Bundle.main.resourceURL?.appendingPathComponent("web", isDirectory: true)
    private static let types = ["html": "text/html; charset=utf-8", "png": "image/png", "json": "application/json",
                                "js": "text/javascript", "css": "text/css", "svg": "image/svg+xml"]

    func webView(_ webView: WKWebView, start task: WKURLSchemeTask) {
        guard let url = task.request.url, let root else {
            task.didFailWithError(URLError(.badURL))
            return
        }
        var path = url.path
        if path.isEmpty || path == "/" { path = "/index.html" }
        let file = root.appendingPathComponent(String(path.dropFirst())).standardizedFileURL
        guard file.path.hasPrefix(root.standardizedFileURL.path), let data = try? Data(contentsOf: file) else {
            let notFound = HTTPURLResponse(url: url, statusCode: 404, httpVersion: "HTTP/1.1", headerFields: nil)!
            task.didReceive(notFound)
            task.didFinish()
            return
        }
        let type = BundleSchemeHandler.types[file.pathExtension.lowercased()] ?? "application/octet-stream"
        let response = HTTPURLResponse(url: url, statusCode: 200, httpVersion: "HTTP/1.1",
                                       headerFields: ["Content-Type": type, "Content-Length": String(data.count),
                                                      "Cache-Control": "no-cache"])!
        task.didReceive(response)
        task.didReceive(data)
        task.didFinish()
    }

    func webView(_ webView: WKWebView, stop task: WKURLSchemeTask) {}
}
