import UIKit

@main
final class AppDelegate: UIResponder, UIApplicationDelegate {}

/// Fönstret skapas i en scen. Det är ett krav i appar som byggs med iOS 27 SDK (Xcode 27) och senare:
/// utan scen kraschar appen vid start. Klassen pekas ut i Info.plist, UIApplicationSceneManifest.
final class SceneDelegate: UIResponder, UIWindowSceneDelegate {
    var window: UIWindow?

    func scene(_ scene: UIScene, willConnectTo session: UISceneSession, options connectionOptions: UIScene.ConnectionOptions) {
        guard let windowScene = scene as? UIWindowScene else { return }
        let window = UIWindow(windowScene: windowScene)
        window.rootViewController = WebViewController()
        window.makeKeyAndVisible()
        self.window = window
    }
}
