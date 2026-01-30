# 📚 Library Management System (LMS)

A modern, professional **Library Management System** built with **Django 6.0** and **Tailwind CSS**. This system provides a complete solution for managing books, students, book requests, issuance, and returns with an intuitive, responsive user interface.

![Django](https://img.shields.io/badge/Django-6.0+-092E20?style=flat&logo=django&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=flat&logo=python&logoColor=white)
![TailwindCSS](https://img.shields.io/badge/Tailwind_CSS-3.x-38B2AC?style=flat&logo=tailwind-css&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-07405E?style=flat&logo=sqlite&logoColor=white)

---

## ✨ Features

### 🔐 Authentication & Authorization
- User registration with validation
- Secure login/logout system
- Role-based access control (Student/Staff/Admin)
- CSRF protection on all forms
- Session management

### 📖 Book Management
- Browse complete book catalog
- Real-time search by title, author, or category
- Sort books alphabetically
- View availability status
- Track book quantities
- Visual status indicators (Available/Requested/Issued)

### 📝 Book Request System
- Students can request available books
- Prevents duplicate requests
- Status tracking (Requested → Issued → Returned)
- View all personal book requests
- Filter by status
- Due date tracking

### 👨‍💼 Staff Dashboard
- **Real-time Statistics**:
  - Total books in library
  - Currently issued books
  - Pending requests count
  - Total students
  - Overdue books alert

- **Pending Requests Management**:
  - View all pending book requests
  - One-click approval system
  - Automatic status updates
  - Inventory management

- **Issue Management Tabs**:
  - **Issued Books**: Track all active loans with due dates
  - **Overdue Books**: Highlighted alerts for late returns
  - **Returned Books**: Historical transaction records

- **Quick Actions**:
  - Accept pending requests
  - Process book returns
  - View recent activity feed
  - Monitor most borrowed books

### 🎨 Modern UI/UX
- Fully responsive design (Mobile, Tablet, Desktop)
- Professional Tailwind CSS styling
- Smooth animations and transitions
- Intuitive navigation
- Color-coded status badges
- Toast notifications for user feedback
- Font Awesome icons throughout

---

## 🏗️ System Architecture

### Database Models

```
User (Django built-in)
  └── Student (OneToOne)
        └── Issues (ForeignKey reverse)

Author
  └── Books (ForeignKey reverse)

Book
  ├── Author (ForeignKey)
  └── Issues (ForeignKey reverse)

Issue
  ├── Student (ForeignKey)
  ├── Book (ForeignKey)
  └── Status: requested → issued → returned/overdue

Fine
  └── Issue (OneToOne)
```

### Model Details

| Model | Fields | Purpose |
|-------|--------|---------|
| **Author** | name | Store book authors |
| **Book** | title, author, category, total_quantity, available_quantity | Manage book inventory |
| **Student** | user, student_id, department | Extend user with student info |
| **Issue** | student, book, issue_date, return_date, status, requested_at | Track book transactions |
| **Fine** | issue, amount, paid, created_at | Calculate overdue fines (₹10/day) |

---

## 🚀 Quick Start

### Prerequisites

- Python 3.14+
- pip (Python package manager)
- Git (optional)

### Installation

1. **Clone the repository** (or download ZIP):
```bash
git clone <repository-url>
cd lms
```

2. **Create virtual environment** (recommended):
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. **Install dependencies**:
```bash
pip install django
```

4. **Run database migrations**:
```bash
python manage.py migrate
```

5. **Create superuser** (admin account):
```bash
python manage.py createsuperuser
```
Follow the prompts to set username, email, and password.

6. **Start development server**:
```bash
python manage.py runserver
```

7. **Access the application**:
- **Home Page**: http://localhost:8000/
- **Admin Panel**: http://localhost:8000/admin/
- **Dashboard**: http://localhost:8000/dashboard/ (staff only)

---

## 📱 Usage Guide

### For Students

1. **Register an Account**
   - Click "Signup" on the home page
   - Fill in your details (name, username, email, password)
   - Login automatically after registration

2. **Browse Books**
   - View all available books on the home page
   - Use the search bar to find specific books
   - Filter by title, author, or category

3. **Request a Book**
   - Click the "Request" button on any available book
   - View your pending requests on "My Books" page
   - Wait for staff approval

4. **Track Your Books**
   - Navigate to "My Books" from the menu
   - See all your requested and issued books
   - Check due dates for returns

> **Note**: You need a Student profile (created by admin) to request books.

### For Staff/Admin

1. **Login as Staff**
   - Use your staff credentials to login
   - Click "Dashboard" in the navigation

2. **Manage Pending Requests**
   - View all pending book requests
   - Click "Accept" to approve and issue books
   - Book quantity automatically decreases

3. **Track Issued Books**
   - Use the "Issued" tab to see active loans
   - Monitor due dates
   - Check "Overdue" tab for late returns

4. **Process Returns**
   - Click "Return" button when student returns book
   - Status changes to "Returned"
   - Book quantity automatically increases

5. **View Analytics**
   - Check dashboard statistics
   - View recent activity feed
   - Monitor most borrowed books

### Admin Setup (First Time)

1. **Login to Admin Panel**: http://localhost:8000/admin/

2. **Add Authors**:
   - Navigate to "Authors"
   - Click "Add Author"
   - Enter author name

3. **Add Books**:
   - Navigate to "Books"
   - Click "Add Book"
   - Enter: Title, Author, Category, Total Quantity, Available Quantity

4. **Create Student Profiles**:
   - Navigate to "Students"
   - Click "Add Student"
   - Select user, enter Student ID and Department

---

## 🗂️ Project Structure

```
lms/
├── accounts/              # User & Student management
│   ├── models.py         # Student model
│   ├── views.py          # Login, signup, check student ID
│   └── urls.py           # Account routes
│
├── books/                # Book & Author management
│   ├── models.py         # Book, Author models
│   ├── views.py          # Home, search, request book
│   ├── urls.py           # Book routes
│   └── templatetags/     # Custom template filters
│
├── issues/               # Issue/Request management
│   ├── models.py         # Issue model
│   ├── views.py          # My issues view
│   └── urls.py           # Issue routes
│
├── dashboard/            # Staff dashboard
│   ├── views.py          # Dashboard, accept/return issues
│   └── urls.py           # Dashboard routes
│
├── fines/                # Fine calculation
│   ├── models.py         # Fine model
│   └── views.py          # Fine calculation logic
│
├── core/                 # Project settings
│   ├── settings.py       # Django configuration
│   ├── urls.py           # Main URL routing
│   └── wsgi.py           # WSGI config
│
├── templates/            # HTML templates
│   ├── base.html         # Master template
│   ├── books/
│   │   └── home.html     # Book catalog
│   ├── accounts/
│   │   ├── login.html    # Login page
│   │   ├── signup.html   # Registration
│   │   └── my_issues.html # Student's books
│   └── dashboard/
│       └── dashboard.html # Staff dashboard
│
├── db.sqlite3            # SQLite database
├── manage.py             # Django CLI
└── README.md             # This file
```

---

## 🌐 URL Routes

| URL | View | Access | Description |
|-----|------|--------|-------------|
| `/` | `books.home` | Public | Home page with book catalog |
| `/login/` | `accounts.login_view` | Public | User login |
| `/logout/` | Django LogoutView | Auth | User logout |
| `/accounts/signup/` | `accounts.signup` | Public | User registration |
| `/accounts/my-books/` | `issues.my_issues` | Student | View personal book requests |
| `/request-book/` | `books.request_book` | Student | Request a book (POST) |
| `/dashboard/` | `dashboard.dashboard` | Staff | Staff dashboard |
| `/dashboard/accept-issue/<id>/` | `dashboard.accept_issue` | Staff | Approve book request |
| `/dashboard/return-issue/<id>/` | `dashboard.return_issue` | Staff | Process book return |
| `/admin/` | Django Admin | Admin | Admin panel |

---

## 🎨 Design System

### Color Palette
- **Primary**: Blue (#3B82F6 - #1E40AF)
- **Success**: Green (#10B981)
- **Warning**: Orange (#F59E0B)
- **Danger**: Red (#EF4444)
- **Neutral**: Gray (#6B7280 - #1F2937)

### Typography
- **Font Family**: System fonts (San Francisco, Segoe UI, Roboto)
- **Icons**: Font Awesome 6.4

### Components
- Responsive grid layouts
- Card-based design
- Gradient backgrounds
- Smooth hover effects
- Color-coded status badges

---

## 🔒 Security Features

- **CSRF Protection**: All forms protected with CSRF tokens
- **Authentication**: Login required for sensitive operations
- **Authorization**: Role-based access control (Student/Staff)
- **Session Security**: Secure session management
- **Input Validation**: Server-side validation on all inputs
- **SQL Injection Prevention**: Django ORM protects queries
- **XSS Protection**: Template auto-escaping enabled

---

## 🧪 Testing

### Manual Testing Scenarios

**Test 1: User Registration**
```
1. Navigate to /accounts/signup/
2. Fill all fields with valid data
3. Submit form
4. Verify account created and auto-login
```

**Test 2: Book Request**
```
1. Login as student
2. Search for available book
3. Click "Request" button
4. Verify request created
5. Check /accounts/my-books/ for pending request
```

**Test 3: Staff Approval**
```
1. Login as staff
2. Navigate to /dashboard/
3. View pending requests
4. Click "Accept" on a request
5. Verify book quantity decreased
6. Check "Issued" tab for the issue
```

**Test 4: Book Return**
```
1. In dashboard, go to "Issued" tab
2. Click "Return" on an issue
3. Verify status changed to "Returned"
4. Check book quantity increased
```

---

## 📊 Database Schema

### SQL Relationships
```sql
-- Core Tables
CREATE TABLE books_author (
    id INTEGER PRIMARY KEY,
    name VARCHAR(100) UNIQUE
);

CREATE TABLE books_book (
    id INTEGER PRIMARY KEY,
    title VARCHAR(200),
    author_id INTEGER REFERENCES books_author(id),
    category VARCHAR(100),
    total_quantity INTEGER,
    available_quantity INTEGER
);

CREATE TABLE accounts_student (
    id INTEGER PRIMARY KEY,
    user_id INTEGER UNIQUE REFERENCES auth_user(id),
    student_id VARCHAR(20) UNIQUE,
    department VARCHAR(100)
);

CREATE TABLE issues_issue (
    id INTEGER PRIMARY KEY,
    student_id INTEGER REFERENCES accounts_student(id),
    book_id INTEGER REFERENCES books_book(id),
    issue_date DATE,
    return_date DATE,
    status VARCHAR(10),
    requested_at DATETIME
);

CREATE TABLE fines_fine (
    id INTEGER PRIMARY KEY,
    issue_id INTEGER UNIQUE REFERENCES issues_issue(id),
    amount DECIMAL(6,2),
    paid BOOLEAN,
    created_at DATETIME
);
```

---

## 🚧 Known Limitations

1. **Student Profile Requirement**: Users created via signup don't automatically get a Student profile. Admin must create it manually in the admin panel.

2. **Hard Refresh After Login**: Due to CSRF token rotation, you may need to hard refresh (Ctrl+Shift+R) after login if forms don't submit.

3. **No Profile Page**: The user profile link in navigation is a placeholder (no dedicated profile page implemented).

4. **Fine Calculation**: Fine model exists but automatic calculation is not integrated into the UI yet.

---

## 🛠️ Technologies Used

| Technology | Purpose | Version |
|------------|---------|---------|
| Django | Backend framework | 6.0.1 |
| Python | Programming language | 3.14 |
| SQLite | Development database | 3.x |
| Tailwind CSS | Frontend styling | 3.x (CDN) |
| Font Awesome | Icons | 6.4 (CDN) |
| HTML5 | Markup | - |
| JavaScript | Interactivity | ES6 |

---

## 📈 Future Enhancements

- [ ] Email notifications for book approvals and due dates
- [ ] Book cover image uploads
- [ ] Barcode scanning for quick book issuance
- [ ] Book renewal system
- [ ] Book rating and review system
- [ ] Advanced search filters (year, publisher)
- [ ] Export reports to CSV/PDF
- [ ] SMS notifications for overdue books
- [ ] Multi-language support
- [ ] Mobile application (React Native/Flutter)
- [ ] Payment integration for fines
- [ ] Book reservation system
- [ ] Reading history and recommendations

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 License

This project is open source and available under the MIT License.

---

## 👨‍💻 Author

**Ranish Bhattarai**

---

## 📞 Support

For issues, questions, or suggestions:
- Create an issue in the repository
- Contact: support@lms.com
- Phone: +1-XXX-XXX-XXXX

---

## 🙏 Acknowledgments

- Django Documentation
- Tailwind CSS Community
- Font Awesome Icons
- Stack Overflow Community

---

## 📚 Documentation

For more detailed documentation, see:
- [Practical Exam Documentation](PRACTICAL_EXAM_DOCUMENTATION.md) - Complete feature documentation
- [Architecture Guide](ARCHITECTURE.md) - System architecture diagrams
- [Setup Guide](SETUP_GUIDE.md) - Detailed installation instructions
- [Template Reference](TEMPLATE_REFERENCE.md) - UI component library

---

**Last Updated**: January 30, 2026  
**Version**: 1.0.0  
**Status**: ✅ Production Ready

---

<div align="center">
Made with ❤️ using Django and Tailwind CSS
</div>
