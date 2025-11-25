# All-in-One Python Tools

A comprehensive Python project that combines multiple useful utilities into a single, easy-to-use application. This project demonstrates practical Python programming with a focus on user-friendly interfaces, security best practices, and modular code design.

## 🎯 Project Overview

**All-in-One Python Tools** is a command-line application that provides four essential utilities:
- An advanced calculator with history and memory features
- A physics calculator for various scientific formulas
- A secure password generator with strength analysis
- A message encryption/decryption tool using Vigenère cipher

This project was created to showcase Python programming skills while providing practical, everyday tools that users can benefit from. The codebase emphasizes clean architecture, security considerations, and user experience.

## 🎓 Project Purpose

This project serves multiple purposes:
- **Educational**: Demonstrates Python concepts including modular programming, input validation, file handling, and security practices
- **Practical**: Provides real-world utilities that can be used daily
- **Learning**: Showcases best practices in code organization, documentation, and user interface design

## 🛠️ Technologies & Tools

- **Language**: Python 3.x
- **Libraries Used**:
  - `math` - Mathematical operations and constants
  - `random` - Password generation
  - `string` - String manipulation
  - `pyperclip` - Clipboard operations (optional)
  - `os` - File system operations
  - `re` - Regular expressions for input sanitization

## ✨ Key Features

### 1. Calculator Module
- Advanced mathematical operations with support for functions (sqrt, sin, cos, tan, etc.)
- Result memory system for chained calculations
- Calculation history (last 5 operations)
- Secure expression evaluation with restricted function access
- Support for constants (π, e)

### 2. Physics Calculator Module
- Multiple physics formula calculations:
  - Speed, Distance, Acceleration
  - Force (Newton's second law)
  - Area calculations (Rectangle, Square, Circle, Triangle)
  - Energy (Work) and Power
- Unit conversion support (m/s, km/h, m², cm², etc.)
- Input validation and error handling

### 3. Password Generator Module
- Customizable password generation (6-50 characters)
- Configurable character sets (uppercase, lowercase, numbers, special characters)
- Password strength analysis (Strong/Medium/Weak)
- Secure password storage (for passwords 30+ characters)
- Clipboard integration for easy copying

### 4. Message Encryption Module
- Vigenère cipher implementation
- Encrypt and decrypt messages with custom keys
- Preserves non-alphabetic characters
- Key validation and error handling

## 📋 Table of Contents

- [Installation](#-installation)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [Module Details](#-module-details)
- [Examples](#-examples)
- [Security Considerations](#-security-considerations)
- [Future Enhancements](#-future-enhancements)

## 🚀 Installation

### Prerequisites
- Python 3.x installed on your system
- pip (Python package manager)

### Setup Steps

1. **Clone or download this repository**
   ```bash
   git clone <repository-url>
   cd all_in_one
   ```

2. **Install optional dependency** (for clipboard functionality)
   ```bash
   pip install pyperclip
   ```
   
   > **Note**: `pyperclip` is optional. The application will work without it, but clipboard copying in the password generator won't be available.

3. **Run the application**
   ```bash
   python main.py
   ```

## 💻 Usage

### Starting the Application

Run the main script:
```bash
python main.py
```

### Main Menu

You'll be presented with a menu:
```
=== Main Menu ===
1 - Calculator
2 - Physics
3 - Password Generator
4 - Message Encryption
0 - Exit
```

Select a number to access the corresponding tool. Type `0` to exit.

### Running Individual Modules

Each module can also be run independently:
```bash
python calculator.py
python physic.py
python password_generator.py
python message_encryptor.py
```

## 📁 Project Structure

```
all_in_one/
│
├── main.py                 # Main menu and application entry point
├── calculator.py           # Calculator module with history and memory
├── physic.py              # Physics calculator module
├── password_generator.py   # Password generator with strength analysis
├── message_encryptor.py    # Vigenère cipher encryption/decryption
├── Passwords/             # Directory for saved passwords (auto-created)
│   └── password.txt       # Saved passwords file
├── .gitignore            # Git ignore file
└── README.md             # Project documentation
```

## 📚 Module Details

### Calculator (`calculator.py`)

**Purpose**: Provides an advanced calculator with memory and history features.

**Key Features**:
- Basic arithmetic: `+`, `-`, `*`, `/`
- Math functions: `abs()`, `round()`, `pow()`, `sqrt()`, `sin()`, `cos()`, `tan()`
- Constants: `pi`, `e`
- Result memory using `result` keyword
- Chained calculations (e.g., type `+5` after a calculation)
- History tracking (last 5 calculations)

**Commands**:
- `back`, `exit`, `end` - Return to main menu
- `c`, `clear` - Clear result memory
- `history` - View calculation history

**Security**: Uses restricted `eval()` with a whitelist of allowed functions to prevent code injection.

### Physics Calculator (`physic.py`)

**Purpose**: Calculate various physics formulas with unit support.

**Available Calculations**:
- **Speed**: `v = d / t` (m/s or km/h)
- **Distance**: `d = v × t` (m or km)
- **Acceleration**: `a = (v_final - v_initial) / t` (m/s² or km/h²)
- **Force**: `F = m × a` (Newton's second law)
- **Area**: Rectangle, Square, Circle, Triangle (m² or cm²)
- **Energy**: `E = F × d` (Work)
- **Power**: `P = (F × d) / t`

**Features**:
- Unit conversion support
- Input validation
- Error handling for division by zero

### Password Generator (`password_generator.py`)

**Purpose**: Generate secure, customizable passwords with strength analysis.

**Features**:
- Length: 6-50 characters
- Character types: Uppercase, lowercase, numbers, special characters
- Strength analysis based on length and character variety
- File storage for passwords 30+ characters
- Clipboard integration

**Strength Criteria**:
- **Strong**: ≥12 characters with all 3 types (uppercase, numbers, special)
- **Medium**: ≥8 characters with at least 2 types
- **Weak**: Otherwise

### Message Encryption (`message_encryptor.py`)

**Purpose**: Encrypt and decrypt messages using Vigenère cipher.

**Features**:
- Vigenère cipher implementation
- Key-based encryption (letters only)
- Preserves spaces and punctuation
- Input validation

**Note**: Vigenère cipher is a basic encryption method. For sensitive data, use stronger encryption.

## 📖 Examples

### Calculator
```
Enter your operation: 2 + 3 * 4
Answer: 14
Enter your operation: + 6
Answer: 20
Enter your operation: sqrt(result)
Answer: 4.47
Enter your operation: history
Last results:
1: (2 + 3 * 4 = 14)
2: (20 = 20)
3: (sqrt(20) = 4.47)
```

### Physics Calculator
```
=== Welcome to the complex operations ===
speed
Do you wanna measure in 'km/h' or 'm/s'? m/s
Enter the distance traveled (m): 100
Enter the time (s): 10
The speed is 10.00 m/s
```

### Password Generator
```
Enter the length you want for the password: 16
Include uppercase letters? (yes/no): yes
Include special characters? (yes/no): yes
Include numbers? (yes/no): yes

Generated password: K9#mP2@vX7$qL4nR
Password strength: Strong
```

### Message Encryption
```
Enter (E) to start encrypting your message...
E
Enter your message: hello world
Enter the key(WITHOUT SPACES): secretkey
Your encrypted message is: 
zincfsyvph
```

## 🔒 Security Considerations

### Calculator
- Uses restricted `eval()` with a whitelist of allowed functions
- Prevents code injection by disabling built-in functions
- Only allows predefined safe mathematical operations

### Password Generator
- Passwords are saved in plain text files
- **Important**: Keep the `Passwords/` directory secure
- Consider using encryption for stored passwords in production

### Message Encryption
- Vigenère cipher is a basic encryption method
- Suitable for learning and casual use
- **Not recommended** for highly sensitive data
- For production use, consider stronger encryption (AES, etc.)

## 🚧 Future Enhancements

Potential improvements and features for future versions:

- [ ] GUI version using tkinter or PyQt
- [ ] Additional physics formulas (momentum, kinetic energy, etc.)
- [ ] Unit converter module
- [ ] BMI calculator
- [ ] Username generator
- [ ] Text analyzer (word count, character analysis)
- [ ] Enhanced encryption methods
- [ ] Password encryption for stored passwords
- [ ] Export calculation history to file
- [ ] Configuration file for default settings
- [ ] Multi-language support

## 📝 Development Notes

### Code Quality
- Modular design for easy maintenance
- Comprehensive comments and docstrings
- Input validation throughout
- Error handling for edge cases

### Best Practices
- Security-first approach (restricted eval, input sanitization)
- User-friendly error messages
- Consistent code style
- Clear function documentation

## 🤝 Contributing

Contributions are welcome! Areas where help is appreciated:
- Bug fixes
- New features
- Code improvements
- Documentation enhancements
- Testing

Feel free to:
- Submit issues for bugs or feature requests
- Fork the repository
- Create pull requests with improvements

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**Mazen AL-Hajjaji**

- GitHub: [@Mazen-AL-Hajjaji](https://github.com/Mazen-AL-Hajjaji)
- Profile: https://github.com/Mazen-AL-Hajjaji

This project was created as a learning project to demonstrate Python programming skills and best practices.

---

**Thank you for using All-in-One Python Tools!** 🎉

For questions, suggestions, or contributions, please open an issue or submit a pull request.
