# 🎒 LostMate - Campus Lost & Found System

A comprehensive web application designed for university campuses to help students and staff report, search, and claim lost or found items efficiently.

## 🌟 Features

### 👤 User Features
- **User Registration & Authentication**: Secure signup/login system with role-based access
- **Report Lost Items**: Submit detailed reports with photos, descriptions, location, and date
- **Report Found Items**: Register found items with comprehensive details
- **Search & Browse**: Explore all reported items with advanced filtering options
- **Claim System**: Secure claiming process with verification details
- **Responsive Design**: Mobile-friendly interface with multiple theme options

### 👑 Admin Features
- **Admin Dashboard**: Comprehensive management interface
- **Item Management**: View, verify, and manage all reported items
- **Claim Verification**: Review and process user claims
- **User Reports**: Monitor all lost item reports
- **Data Management**: Delete inappropriate or resolved items

### 🎨 UI/UX Features
- **Multiple Themes**: 5 beautiful themes (Blue, Dark, Green, Pink, Classic)
- **Interactive Slider**: Dynamic homepage with campus images
- **Modal System**: Clean popup interfaces for forms
- **Flash Messages**: Real-time feedback system
- **Responsive Layout**: Optimized for all device sizes

## 🛠️ Technology Stack

- **Backend**: Python Flask
- **Database**: SQLite3
- **Frontend**: HTML5, CSS3, JavaScript
- **Security**: Werkzeug password hashing
- **File Upload**: Secure image handling with validation
- **Session Management**: Flask sessions for user authentication

## 📁 Project Structure

```
LostMate/
├── app.py                      # Main Flask application
├── database.db                 # SQLite database (auto-generated)
├── static/
│   ├── css/
│   │   ├── homepage.css        # Main theme styles
│   │   ├── login.css           # Login page styles
│   │   ├── signup.css          # Signup page styles
│   │   ├── userdashboard.css   # User dashboard styles
│   │   ├── admindashboard.css  # Admin dashboard styles
│   │   ├── explore-items.css   # Item exploration styles
│   │   └── styles.css          # Additional styles
│   ├── script/
│   │   ├── home-action.js      # Homepage interactions
│   │   ├── userdashboard.js    # User dashboard logic
│   │   ├── admindashboard.js   # Admin dashboard logic
│   │   └── explore-items.js    # Item exploration logic
│   └── uploads/                # User uploaded images
├── templates/
│   ├── index.html              # Homepage
│   ├── login.html              # Login page
│   ├── signup.html             # Registration page
│   ├── userdashboard.html      # User dashboard
│   ├── admindashboard.html     # Admin dashboard
│   ├── explore-items.html      # Item browsing page
│   ├── 404.html                # Error page
│   └── 500.html                # Server error page
├── README.md                   # Project documentation
└── requirements.txt            # Python dependencies
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/lostmate.git
   cd lostmate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Access the application**
   - Open your browser and go to `http://localhost:5000`
   - The database will be automatically created on first run

### Default Admin Account
- **Email**: `indiavivo956@gmail.com`
- **Password**: `admin1234`

## 💾 Database Schema

### Users Table
- `id`: Primary key
- `name`: User's full name
- `email`: Unique email address
- `password`: Hashed password
- `mobile`: Phone number
- `role`: User role (user/admin)

### Items Table
- `id`: Primary key
- `name`: Item name
- `photo`: Image path
- `item_type`: lost/found
- `status`: claimed/unclaimed
- `report_by`: User ID who reported
- `upload_date`: Report date
- `description`: Item description
- `place`: Location details
- `date_detail`: When lost/found

### Claims Table
- `id`: Primary key
- `item_id`: Reference to item
- `claimer_name`: Claimer's name
- `claimer_email`: Claimer's email
- `claimer_mobile`: Claimer's phone
- `claim_place`: Where they lost/found it
- `claim_date`: When they lost/found it
- `claim_status`: Claim status
- `claim_time`: Claim timestamp

## 🔧 Configuration

### File Upload Settings
- **Allowed formats**: JPG, JPEG, PNG, GIF
- **Upload directory**: `static/uploads/`
- **File size**: No specific limit (can be configured)

### Security Features
- Password hashing using Werkzeug
- SQL injection prevention with parameterized queries
- File upload validation
- Session-based authentication
- CSRF protection through Flask sessions

## 📱 Usage Guide

### For Students/Staff (Users)
1. **Register**: Create an account with your details
2. **Login**: Access your dashboard
3. **Report Items**: 
   - Lost: Provide item details, location, and date lost
   - Found: Submit found item information
4. **Explore**: Browse all items using filters
5. **Claim**: Submit claim requests for your lost items

### For Administrators
1. **Login**: Use admin credentials
2. **Monitor**: View all reported items and claims
3. **Verify**: Review and approve legitimate claims
4. **Manage**: Delete inappropriate or resolved items
5. **Reports**: Access comprehensive lost item reports

## 🎨 Themes

LostMate includes 5 beautiful themes:
- **🌤️ Blue (Default)**: Professional blue gradient
- **🌙 Dark**: Dark mode for low-light usage
- **🌳 Green**: Nature-inspired green theme
- **🌸 Pink**: Vibrant pink aesthetic
- **📜 Classic**: Traditional brown/gold theme

## 🔒 Security Considerations

- All passwords are hashed using Werkzeug's security functions
- SQL injection protection through parameterized queries
- File upload validation prevents malicious files
- Session-based authentication with secure session keys
- Admin-only routes protected with role verification

## 🐛 Error Handling

- Custom 404 and 500 error pages
- Comprehensive form validation
- Flash message system for user feedback
- Graceful handling of database errors
- File upload error management

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 👨‍💻 Author

**Shubhankar Maity**
- Email: indiavivo956@gmail.com
- GitHub: [@yourusername](https://github.com/yourusername)

## 🙏 Acknowledgments

- Flask community for excellent documentation
- University community for inspiration
- Open source contributors

## 📞 Support

If you encounter any issues or have questions:
1. Check the existing issues on GitHub
2. Create a new issue with detailed information
3. Contact the maintainer at indiavivo956@gmail.com

---

**⭐ If you find this project helpful, please consider giving it a star on GitHub!**