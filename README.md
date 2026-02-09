# eBay E2E Testing Project

## 📋 Project Overview

Automated End-to-End testing framework for eBay shopping flow using:
- **Playwright** - Browser automation
- **Python** - Programming language
- **Pytest** - Testing framework
- **POM (Page Object Model)** - Design pattern
- **Data-Driven** - External test data

---

## 🏗️ Architecture

### Clean Architecture - 3 Layers:
```
┌─────────────────────────────────────────┐
│         Tests Layer                     │  ← Business scenarios
│  (test_shopping_flow.py)                │
└─────────────────────────────────────────┘
                  ↓
┌─────────────────────────────────────────┐
│       Service Layer                     │  ← Business logic
│  (ShoppingService)                      │
│  - login_as_guest()                     │
│  - search_items_by_name_under_price()   │
│  - add_items_to_cart()                  │
│  - assert_cart_total_not_exceeds()      │
└─────────────────────────────────────────┘
                  ↓
┌─────────────────────────────────────────┐
│         Pages Layer (POM)               │  ← UI interactions
│  - LoginPage                            │
│  - HomePage                             │
│  - SearchResultsPage                    │
│  - ItemPage                             │
│  - CartPage                             │
└─────────────────────────────────────────┘
```

### OOP Principles:
- **Inheritance**: All pages inherit from `BasePage`
- **Encapsulation**: Locators and methods encapsulated in page classes
- **Abstraction**: Service layer abstracts complex workflows

---

## 📁 Project Structure
```
ebay-e2e-tests/
├── pages/                  # Page Objects (POM)
│   ├── base_page.py       # Base class for all pages
│   ├── login_page.py
│   ├── home_page.py
│   ├── search_results_page.py
│   ├── item_page.py
│   └── cart_page.py
├── core/                   # Business Logic
│   └── shopping_service.py # 4 main functions
├── tests/                  # Test scenarios
│   ├── conftest.py        # Pytest configuration
│   └── test_shopping_flow.py
├── data/                   # Test Data (Data-Driven)
│   └── test_data.json
├── reports/                # Test reports & screenshots
│   └── screenshots/
├── pytest.ini             # Pytest settings
├── requirements.txt       # Dependencies
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip

### Installation

1. **Clone the repository:**
```bash
git clone https://github.com/YaelChen/new_eBay_e2e_Jan19.git
cd ebay-e2e-tests
```

2. **Create virtual environment:**
```bash
python -m venv venv

# Windows:
venv\Scripts\activate

# Mac/Linux:
source venv/bin/activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
playwright install
```

---

## ▶️ Running Tests

### Run all tests:
```bash
pytest
```

### Run specific test:
```bash
pytest tests/test_shopping_flow.py::TestShoppingFlow::test_guest_shopping_flow
```

### Run by marker:
```bash
# Smoke tests only (fast)
pytest -m smoke

# E2E tests only
pytest -m e2e
```

### Run with HTML report:
```bash
pytest --html=reports/report.html --self-contained-html
```

### View results:
- **HTML Report**: Open `reports/report.html` in browser
- **Screenshots**: Check `reports/screenshots/`

---

## 📊 Test Data (Data-Driven)

Edit `data/test_data.json` to add/modify test scenarios:
```json
{
  "test_scenarios": [
    {
      "test_name": "Shoes under $100",
      "search_term": "running shoes",
      "max_price": 100,
      "items_limit": 5
    }
  ]
}
```

Adding a new scenario automatically creates a new test! ✨

---

## 🔑 Main Functions

### 1. `login_as_guest()`
- Uses eBay's guest mode (no authentication required)
- Alternative: `login_with_credentials(email, password)` (requires real account)

### 2. `search_items_by_name_under_price(query, max_price, limit)`
- Searches for items matching query
- Applies price filter (0 - max_price)
- Collects up to `limit` items
- **Pagination support**: Automatically moves to next page if needed
- Returns list of item URLs (can be 0 if none found)

### 3. `add_items_to_cart(urls)`
- Iterates through URLs
- Selects first variant if available (color/size)
- Adds item to cart
- Saves screenshot for each item

### 4. `assert_cart_total_not_exceeds(budget_per_item, items_count)`
- Opens cart
- Reads subtotal
- Calculates threshold: `budget_per_item × items_count`
- Asserts: `actual_total ≤ threshold`
- Saves cart screenshot

---

## ⚙️ Configuration

### pytest.ini
- Test discovery rules
- HTML report settings
- Markers definition

### conftest.py
- Browser configuration (viewport, locale)
- Fixtures (page, test_data)
- Screenshots directory creation

---

## 🎯 Test Scenarios

### Full E2E Flow:
1. ✅ Login as guest
2. ✅ Search "running shoes" under $100
3. ✅ Collect 5 items (with pagination if needed)
4. ✅ Add all items to cart (with variant selection)
5. ✅ Verify total ≤ $500 ($100 × 5)

### Data-Driven:
- Automatically runs for each scenario in JSON
- Easy to add new test cases

---

## 🚧 Limitations & Assumptions

### Login:
- **Default**: Guest mode (no authentication)
- **Reason**: eBay supports guest checkout
- **Alternative**: Real login available but requires credentials

### Currency:
- Assumes USD ($)
- Prices extracted with regex from displayed text

### Pagination:
- Maximum 3 pages to prevent infinite loops
- Stops if no "Next" button found

### Variants:
- Selects first available option
- Skips items that don't support "Add to Cart"

### Network:
- Tests require internet connection
- May fail if eBay is down or changes structure

---

## 📸 Screenshots

All screenshots saved to: `reports/screenshots/`
- `item_1_added.png`, `item_2_added.png`, ... (per item)
- `cart_final.png` (final cart state)

---

## 🐛 Troubleshooting

### Test fails with "No items found":
- Check if search term is valid
- Try increasing max_price
- eBay might have changed structure

### "Add to cart" fails:
- Some items don't support direct add-to-cart
- Tests skip these items and continue

### Slow performance:
- Run smoke tests first: `pytest -m smoke`
- Reduce `items_limit` in test data

---

## 📈 Future Improvements

- [ ] Add Allure reporting
- [ ] Implement headless mode option
- [ ] Add more assertions (item titles, prices)
- [ ] Support multiple currencies
- [ ] Parallel test execution

---

## 👤 Author

Yael Chen

---

## 📄 License

This project is for educational purposes.

