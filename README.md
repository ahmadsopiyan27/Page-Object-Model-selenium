# Selenium Python Page Object Framework

End-to-end web automation for SauceDemo using Python, Selenium WebDriver, Pytest, and the Page Object Model.

## Coverage

- Valid login
- Data-driven invalid-login validation
- Complete multi-product checkout journey
- Automatic screenshots for failed scenarios
- Self-contained Pytest HTML report
- Headless regression execution in GitHub Actions

## Design

```text
.
├── config.py          # Environment-backed runtime settings
├── locaters/          # Stable Selenium locator tuples
├── pages/             # Reusable page behavior and explicit waits
├── tests/             # Business-focused positive and negative scenarios
├── conftest.py        # Browser lifecycle and failure evidence
└── pytest.ini         # Test paths and markers
```

The test scenarios contain business intent only. Browser setup, synchronization, locators, and evidence capture are handled by reusable framework layers.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
pytest -v --html=reports/selenium-report.html --self-contained-html
```

Selenium Manager resolves the compatible ChromeDriver automatically. Set `HEADLESS=false` in `.env` to watch the browser locally.

## Configuration

| Variable | Default | Purpose |
| --- | --- | --- |
| `BASE_URL` | `https://www.saucedemo.com/` | Application environment |
| `BROWSER` | `chrome` | Browser selection |
| `HEADLESS` | `true` | Headless/local execution mode |
| `WAIT_TIMEOUT` | `10` | Explicit-wait timeout in seconds |
| `TEST_USERNAME` | `standard_user` | Demo login username |
| `TEST_PASSWORD` | `secret_sauce` | Demo login password |

## Continuous integration

Every push and pull request runs the regression suite in headless Chrome. The workflow uploads the HTML report and any failure screenshots as downloadable evidence.
