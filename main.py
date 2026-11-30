class SimpleAgent:
    """
    A simple rule-based AI agent that responds to customer queries.
    This agent simulates a basic chatbot for demonstration purposes.
    """
    def respond(self, query: str) -> str:
        query_lower = query.lower()

        # --- Agent's decision logic based on keywords ---
        # The order of these rules can affect the outcome for ambiguous queries.
        if "iade" in query_lower or "geri gönderme" in query_lower:
            return "İade işlemleri için web sitemizdeki iade politikasını inceleyebilirsiniz. Size yardımcı olmaktan mutluluk duyarız."
        elif "sipariş" in query_lower or "kargo" in query_lower:
            return "Sipariş durumunuzu kontrol etmek için lütfen sipariş numaranızı girin. En kısa sürede size bilgi vereceğiz."
        elif "merhaba" in query_lower or "selam" in query_lower or "hi" in query_lower:
            return "Merhaba! Size nasıl yardımcı olabilirim?"
        elif "teşekkür" in query_lower or "sağ ol" in query_lower:
            return "Rica ederim! Başka bir konuda yardımcı olabilir miyim?"
        elif "iletişim" in query_lower or "telefon" in query_lower:
            return "Müşteri hizmetlerimize 0850 123 45 67 numaralı telefondan ulaşabilirsiniz."
        else:
            return "Üzgünüm, sorunuzu tam olarak anlayamadım. Lütfen daha açık ifade eder misiniz?"

def evaluate_agent(agent: SimpleAgent, test_set: list[tuple[str, str]]):
    """
    Evaluates the given AI agent against a predefined test set.
    This function demonstrates the 'practical test set approach' for agent evaluation.
    """
    print("--- Yapay Zeka Ajanı Test Seti Değerlendirmesi ---")
    print("Evaluating agent with a practical test set...")

    passed_tests = 0
    total_tests = len(test_set)

    for i, (query, expected_response) in enumerate(test_set):
        actual_response = agent.respond(query)
        
        print(f"\nTest {i+1} / {total_tests}:")
        print(f"  Soru (Query): '{query}'")
        print(f"  Beklenen (Expected): '{expected_response}'")
        print(f"  Gerçekleşen (Actual):   '{actual_response}'")

        if actual_response == expected_response:
            print("  Sonuç (Result): ✅ BAŞARILI (PASSED)")
            passed_tests += 1
        else:
            print("  Sonuç (Result): ❌ BAŞARISIZ (FAILED)")
            print(f"  Fark (Mismatch): Beklenen '{expected_response}', Alınan '{actual_response}'")

    print("\n--- Değerlendirme Özeti (Evaluation Summary) ---")
    print(f"Toplam Test Sayısı (Total Tests): {total_tests}")
    print(f"Başarılı Testler (Passed): {passed_tests}")
    print(f"Başarısız Testler (Failed): {total_tests - passed_tests}")
    success_rate = (passed_tests / total_tests * 100) if total_tests > 0 else 0
    print(f"Başarı Oranı (Success Rate): {success_rate:.2f}%")

    if passed_tests == total_tests:
        print("\n🎉 Tüm testler başarıyla geçti! Ajan beklenen performansı sergiliyor.")
    else:
        print("\n⚠️ Bazı testler başarısız oldu. Ajanın daha fazla iyileştirmeye ihtiyacı olabilir.")

if __name__ == "__main__":
    # Instantiate our simple AI agent
    customer_agent = SimpleAgent()

    # --- Define a practical test set for the agent ---
    # Each tuple contains (input_query, expected_response).
    # This set covers common scenarios, variations, and edge cases.
    test_cases = [
        ("Merhaba, nasılsınız?", "Merhaba! Size nasıl yardımcı olabilirim?"), # Standard greeting
        ("Siparişimin durumu nedir acaba?", "Sipariş durumunuzu kontrol etmek için lütfen sipariş numaranızı girin. En kısa sürede size bilgi vereceğiz."), # Order status
        ("Ürünü iade etmek istiyorum.", "İade işlemleri için web sitemizdeki iade politikasını inceleyebilirsiniz. Size yardımcı olmaktan mutluluk duyarız."), # Return request
        ("Çok teşekkür ederim!", "Rica ederim! Başka bir konuda yardımcı olabilir miyim?"), # Thank you
        ("Kargo ne zaman gelir?", "Sipariş durumunuzu kontrol etmek için lütfen sipariş numaranızı girin. En kısa sürede size bilgi vereceğiz."), # Shipping query (related to order)
        ("Naber?", "Üzgünüm, sorunuzu tam olarak anlayamadım. Lütfen daha açık ifade eder misiniz?"), # Unrecognized informal greeting
        ("İade ve sipariş hakkında bilgi alabilir miyim?", "İade işlemleri için web sitemizdeki iade politikasını inceleyebilirsiniz. Size yardımcı olmaktan mutluluk duyarız."), # Ambiguous query, tests rule priority
        ("Müşteri hizmetleri telefon numaranız nedir?", "Müşteri hizmetlerimize 0850 123 45 67 numaralı telefondan ulaşabilirsiniz."), # Contact info
        ("Hi there!", "Merhaba! Size nasıl yardımcı olabilirim?"), # English greeting (agent handles 'hi')
        ("Bu ürün bozuk çıktı, geri göndermek istiyorum.", "İade işlemleri için web sitemizdeki iade politikasını inceleyebilirsiniz. Size yardımcı olmaktan mutluluk duyarız.") # Variation of return request
    ]

    # Run the evaluation process
    evaluate_agent(customer_agent, test_cases)
