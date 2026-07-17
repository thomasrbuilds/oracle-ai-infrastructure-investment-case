import unittest

from orcl_model import (
    build_summary,
    entry_price_for_target_return,
    financing_dilution,
    load_json,
    FINANCIALS_PATH,
    SCENARIOS_PATH,
)


class OracleModelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.financials = load_json(FINANCIALS_PATH)
        cls.scenarios = load_json(SCENARIOS_PATH)
        cls.summary = build_summary(cls.financials, cls.scenarios)

    def test_historical_revenue_mix_reconciles(self):
        for fiscal_year, values in self.financials["historical"].items():
            components = sum(
                values[key]
                for key in (
                    "cloud_applications_revenue",
                    "cloud_infrastructure_revenue",
                    "software_revenue",
                    "hardware_revenue",
                    "services_revenue",
                )
            )
            self.assertEqual(values["total_revenue"], components, fiscal_year)

    def test_free_cash_flow_reconciles(self):
        for fiscal_year, values in self.financials["historical"].items():
            self.assertEqual(
                values["free_cash_flow"],
                values["operating_cash_flow"] - values["capital_expenditures"],
                fiscal_year,
            )

    def test_scenario_terminal_prices(self):
        prices = {
            row["scenario"]: row["terminal_price"]
            for row in self.summary["scenarios_at_115"]
        }
        self.assertEqual(prices, {"Bear": 99.0, "Base": 225.0, "Bull": 357.0})

    def test_atm_dilution_math(self):
        dilution = financing_dilution(self.financials, 115.0)
        self.assertAlmostEqual(dilution["atm_new_shares_millions"], 173.91, places=2)
        self.assertAlmostEqual(
            dilution["atm_new_shares_as_percent_of_current"], 6.04, places=2
        )

    def test_target_return_entry_price(self):
        price = entry_price_for_target_return(225, 2, 4, 0.20)
        self.assertAlmostEqual(price, 112.36, places=1)


if __name__ == "__main__":
    unittest.main()
