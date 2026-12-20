import StoreKit

/// Köp av Yatzy Mentor Pro via App Store (StoreKit 2).
/// StoreKit kontrollerar Apples signatur på varje köp; bara verifierade köp låser upp Pro.
@MainActor
final class Store {
    static let productID = "yatzy_pro"

    enum Outcome { case owned, cancelled, pending, failed }

    private(set) var product: Product?
    /// Anropas när ett köp blir klart utanför köpflödet (t.ex. godkänt av förälder, eller köpt på en annan enhet).
    var onOwned: (() -> Void)?
    private var updates: Task<Void, Never>?

    init() {
        updates = Task { [weak self] in
            for await result in Transaction.updates {
                await self?.handle(result)
            }
        }
    }

    deinit { updates?.cancel() }

    /// Hämtar produkten och returnerar priset i användarens valuta, t.ex. "49,00 kr".
    func load() async -> String? {
        if product == nil {
            product = try? await Product.products(for: [Store.productID]).first
        }
        return product?.displayPrice
    }

    /// Har användaren köpt Pro (och inte fått pengarna tillbaka)?
    func owned() async -> Bool {
        for await result in Transaction.currentEntitlements {
            if case .verified(let t) = result, t.productID == Store.productID, t.revocationDate == nil {
                return true
            }
        }
        return false
    }

    func buy() async -> Outcome {
        _ = await load()
        guard let product else { return .failed }
        do {
            switch try await product.purchase() {
            case .success(let verification):
                guard case .verified(let t) = verification else { return .failed }
                await t.finish()
                return .owned
            case .userCancelled:
                return .cancelled
            case .pending:
                return .pending
            @unknown default:
                return .failed
            }
        } catch {
            return .failed
        }
    }

    /// "Återställ köp": synkar med App Store och kollar om Pro finns.
    func restore() async -> Bool {
        try? await AppStore.sync()
        return await owned()
    }

    private func handle(_ result: VerificationResult<Transaction>) async {
        guard case .verified(let t) = result else { return }
        await t.finish()
        if t.productID == Store.productID && t.revocationDate == nil {
            onOwned?()
        }
    }
}
