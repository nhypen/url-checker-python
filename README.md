# 🌐 URL Checker (Python)

Simple CLI tool to check URL availability and HTTP status codes.

## 🚀 Features

* Check if a URL is valid (http/https)
* Check website availability
* Display HTTP status codes (200, 404, etc.)
* Handle connection errors and timeouts
* Check multiple URLs at once
* Save results to a file (`wyniki.txt`)

---

## 🛠️ Technologies

* Python 3
* requests library

---

## ▶️ How to run

1. Clone the repository:

```
git clone https://github.com/nhypen/url-checker-python.git
```

2. Go to project folder:

```
cd url-checker-python
```

3. Install dependencies:

```
pip install requests
```

4. Run the program:

```
python url_checker.py
```

---

## 💻 Usage

After running, you will see a menu:

```
=== URL CHECKER ===
1. Check single URL
2. Check multiple URLs
3. Exit
```

### Example:

```
Podaj URL: https://google.com
✅ https://google.com działa (Status: 200)
```

---

## 📁 Output file

If you choose to save results, they will be stored in:

```
wyniki.txt
```

Each check is saved with date and time.

---

## ❗ Example errors handled

* Invalid URL format
* Connection errors
* Timeout errors
* Other request exceptions

---

## 📌 Project purpose

This project was created as a beginner-friendly Python CLI application to practice:

* working with functions
* error handling (try/except)
* working with user input
* using external libraries

---

## Author
nhypen

