# Library Management System (LMS) - Practical Exam Documentation

## Project Overview

This is a **modern, professional Library Management System** built with **Django** and **Tailwind CSS**. The system streamlines book management, student registration, book requests, issuance, and return tracking with an intuitive user interface.

---

## Technology Stack

| Layer | Technology | Version |
|-------|-----------|---------|
| **Backend** | Django | 6.0+ |
| **Language** | Python | 3.14 |
| **Database** | SQLite (Dev) / PostgreSQL (Prod) | - |
| **Frontend** | HTML5, Tailwind CSS, JavaScript | 3.x (CDN) |
| **Icons** | Font Awesome | 6.4 |
| **Authentication** | Django Auth | Built-in |

---

## Database Models & Schema

### 1. **Author Model** (books app)
```python
class Author(models.Model):
    name = CharField(max_length=100, unique=True)
```
- **Purpose**: Store book authors
- **Fields**: ID, name
- **Relationship**: One-to-Many with Book

### 2. **Book Model** (books app)
```python
class Book(models.Model):
    title = CharField(max_length=200)
    author = ForeignKey(Author)
    category = CharField(max_length=100)
    total_quantity = PositiveIntegerField()
    available_quantity = PositiveIntegerField()
```
- **Purpose**: Manage book inventory
- **Fields**: ID, title, author, category, total quantity, available quantity
- **Relationships**: ForeignKey to Author

### 3. **Student Model** (accounts app)
```python
class Student(models.Model):
    user = OneToOneField(User)
    student_id = CharField(max_length=20, unique=True)
    department = CharField(max_length=100)
```
- **Purpose**: Extend Django User with student info
- **Fields**: ID, user (OneToOne), student ID, department
- **Relationship**: OneToOne with Django User model

### 4. **Issue Model** (issues app)
```python
class Issue(models.Model):
    student = ForeignKey(Student)
    book = ForeignKey(Book)
    issue_date = DateField(null=True, blank=True)
    return_date = DateField(null=True, blank=True)
    status = CharField(choices=['requested', 'issued', 'returned', 'overdue'])
    requested_at = DateTimeField(auto_now_add=True)
```
- **Purpose**: Track book requests and issuances
- **Fields**: ID, student, book, dates, status, timestamp
- **Status Flow**: requested → issued → returned/overdue
- **Relationships**: ForeignKey to Student and Book

### 5. **Fine Model** (fines app)
```python
class Fine(models.Model):
    issue = OneToOneField(Issue)
    amount = DecimalField(max_digits=6, decimal_places=2)
    paid = BooleanField(default=False)
    created_at = DateTimeField(auto_now_add=True)
```
- **Purpose**: Calculate and track overdue fines
- **Fields**: ID, issue, amount, paid status, timestamp
- **Logic**: ₹10 per day for overdue books

---

## Features Implemented

### A. USER AUTHENTICATION & AUTHORIZATION

#### 1. **User Registration (Signup)**
- **URL**: `/accounts/signup/`
- **Features**:
  - First name, last name, email, username, password
  - Password confirmation validation
  - Duplicate username checking
  - Auto-login after successful signup
  - Form validation with error messages
- **File**: [accounts/views.py](accounts/views.py#L22)

#### 2. **User Login**
- **URL**: `/login/` (custom view)
- **Features**:
  - Username/email authentication
  - CSRF token protection
  - Session management
  - Redirect to home after login
  - Error messages for invalid credentials
- **File**: [accounts/views.py](accounts/views.py#L6)

#### 3. **User Logout**
- **URL**: `/logout/`
- **Features**:
  - Session destruction
  - Redirect to home page
  - Django's built-in LogoutView
- **File**: [core/urls.py](core/urls.py#L12)

#### 4. **Role-Based Access Control**
- **Staff/Admin**: Access dashboard, manage book requests
- **Students**: View books, request books, check their issues
- **Decorators Used**:
  - `@login_required` - Protects student views
  - `@user_passes_test(staff_required)` - Protects admin views
- **File**: [dashboard/views.py](dashboard/views.py#L12-L14)

---

### B. HOME PAGE & BOOK BROWSING

#### 1. **Book Catalog**
- **URL**: `/` (home page)
- **Features**:
  - Display all books in a grid layout
  - Show book title, author, category
  - Display available quantity with color badges
  - Show book request status (Requested/Issued) for authenticated users
- **File**: [templates/books/home.html](templates/books/home.html)

#### 2. **Search & Filtering**
- **Type**: Real-time search
- **Search Fields**:
  - Book title
  - Author name
  - Category
- **Query Method**: Case-insensitive substring matching
- **File**: [books/views.py](books/views.py#L9-L20)

#### 3. **Sorting**
- **Sort Options**:
  - By title (alphabetical)
  - By author (alphabetical)
  - Default order
- **Implementation**: Django ORM `order_by()`
- **File**: [books/views.py](books/views.py#L21-L27)

#### 4. **Visual Status Indicators**
- Green badge: Available books
- Yellow badge: Your request pending
- Blue badge: Book already issued to you
- Dynamic update based on user status
- **File**: [books/views.py](books/views.py#L29-L44)

---

### C. BOOK REQUEST MANAGEMENT

#### 1. **Request Book**
- **URL**: `/request-book/` (POST)
- **Features**:
  - Students can request available books
  - Prevents duplicate requests (same book)
  - Creates Issue with 'requested' status
  - Shows success/error messages
  - Validates student profile exists
- **File**: [books/views.py](books/views.py#L46-L80)

#### 2. **My Books/Issues Page**
- **URL**: `/accounts/my-books/`
- **Features**:
  - View all student's book requests
  - Filter by status (requested, issued)
  - Shows request date and due date
  - Color-coded status badges
  - Display book details
- **File**: [issues/views.py](issues/views.py)

#### 3. **Book Status Tracking**
- **Statuses**:
  - Requested: Waiting for staff approval
  - Issued: Book given to student (14-day loan)
  - Returned: Book returned to library
  - Overdue: Not returned by due date
- **Visual Indicators**: Color-coded in UI
- **File**: [issues/models.py](issues/models.py#L7-L11)

---

### D. STAFF DASHBOARD & MANAGEMENT

#### 1. **Dashboard Overview**
- **URL**: `/dashboard/`
- **Access**: Staff/Admin only
- **Statistics Displayed**:
  - Total books in library
  - Books currently issued
  - Pending book requests
  - Total registered students
  - Number of overdue books
- **Updates**: Real-time from database
- **File**: [dashboard/views.py](dashboard/views.py#L17-L76)

#### 2. **Pending Requests Management**
- **Section**: Top of dashboard
- **Features**:
  - List of all pending requests (status='requested')
  - Student name, book title, request time
  - Accept button for each request
  - Instant status update on click
- **Action**: Changes status to 'issued', sets 14-day due date
- **File**: [templates/dashboard/dashboard.html](templates/dashboard/dashboard.html#L64-L103)

#### 3. **Issue Management Tabs**

**Tab 1: Issued Books**
- Shows all currently issued books
- Student name, book title, issue date, due date
- Return button to mark as returned
- Decreases book availability when returned
- **File**: [dashboard/views.py](dashboard/views.py#L37-L43)

**Tab 2: Overdue Books**
- Highlights books past due date in red
- Shows days overdue (calculated)
- Urgent action needed indicator
- Quick return action
- **File**: [dashboard/views.py](dashboard/views.py#L45-L52)

**Tab 3: Returned Books**
- Historical record of returns
- Shows completed transactions
- Student name, book, request date
- Read-only reference
- **File**: [dashboard/views.py](dashboard/views.py#L54-L57)

#### 4. **Accept Issue (Issue Book)**
- **Function**: `accept_issue(request, issue_id)`
- **Actions**:
  - Change issue status to 'issued'
  - Set issue date to today
  - Set return date (today + 14 days)
  - Decrease book available quantity by 1
  - Check if book is in stock
  - Show success/error message
- **File**: [dashboard/views.py](dashboard/views.py#L126-L155)

#### 5. **Return Issue (Accept Return)**
- **Function**: `return_issue(request, issue_id)`
- **Actions**:
  - Change issue status to 'returned'
  - Increase book available quantity by 1
  - Free up inventory
  - Show success message
- **File**: [dashboard/views.py](dashboard/views.py#L94-L108)

#### 6. **Dynamic Statistics**
- **Calculations**:
  - Total books: Count all Book objects
  - Books issued: Count Issue with status='issued'
  - Pending requests: Count Issue with status='requested'
  - Total students: Count Student objects
  - Overdue: Count Issue with status='issued' AND return_date < today
- **Updates**: Real-time database queries
- **File**: [dashboard/views.py](dashboard/views.py#L20-L35)

#### 7. **Recent Activity Feed**
- Shows last 10 transactions
- Displays action type (requested, issued, returned)
- Shows student name, book title
- Timestamp of action
- Color-coded by action type
- **File**: [dashboard/views.py](dashboard/views.py#L60-L62)

#### 8. **Top Books Report**
- **Shows**: Most borrowed books
- **Data**: Books ranked by times borrowed
- **Display**: Top 5 books with borrow count
- **Use**: Identifies popular books
- **File**: [dashboard/views.py](dashboard/views.py#L63-L66)

---

### E. FRONTEND FEATURES

#### 1. **Responsive Design**
- Mobile-first approach
- Breakpoints: 320px, 768px, 1024px
- Grid layouts adapt to screen size
- Touch-friendly buttons and forms
- Framework: Tailwind CSS
- **File**: [templates/base.html](templates/base.html)

#### 2. **Navigation Bar**
- Logo with app name
- Search bar (desktop view)
- Conditional menu items:
  - Dashboard link (staff only)
  - My Books link (authenticated)
  - Login link (unauthenticated)
  - User name display
  - Logout button
- Sticky navigation (always visible)
- **File**: [templates/base.html](templates/base.html#L13-L65)

#### 3. **Footer**
- Quick links section
- Contact information
- Copyright notice
- Social links (placeholder)
- Responsive columns
- **File**: [templates/base.html](templates/base.html#L99-L130)

#### 4. **Message Display System**
- Success messages (green)
- Error messages (red)
- Info messages (blue)
- Auto-dismissing notifications
- Uses Django messages framework
- **File**: [templates/base.html](templates/base.html#L70-L78)

#### 5. **Form Handling**
- CSRF token protection on all POST forms
- Form validation before submission
- Error display with field-level messages
- Password confirmation on signup
- Student ID uniqueness check (AJAX)
- **File**: [templates/accounts/login.html](templates/accounts/login.html#L22)

#### 6. **Template Inheritance**
- Base template: [templates/base.html](templates/base.html)
- Child templates extend base
- Consistent layout across pages
- Reusable CSS classes
- **File**: All template files

#### 7. **Custom Template Filters**
- **Filter**: `get_item`
- **Purpose**: Access dictionary values in templates
- **Use**: Get book status from dictionary
- **Example**: `{{ book_status|get_item:book.id }}`
- **File**: [books/templatetags/custom_filters.py](books/templatetags/custom_filters.py)

---

### F. SECURITY FEATURES

#### 1. **CSRF Protection**
- Middleware enabled: `CsrfViewMiddleware`
- Context processor: `django.template.context_processors.csrf`
- Token included in all POST forms
- Token validation on form submission
- **File**: [core/settings.py](core/settings.py#L77)

#### 2. **Authentication Required**
- `@login_required` decorator on protected views
- Students must login to request books
- Admin must login to access dashboard
- Session-based authentication
- **File**: [books/views.py](books/views.py#L45), [issues/views.py](issues/views.py#L10)

#### 3. **Authorization Checks**
- `@user_passes_test(staff_required)` for admin views
- Student profile verification before actions
- Role-based access control
- Permission checking
- **File**: [dashboard/views.py](dashboard/views.py#L12-L14)

#### 4. **Input Validation**
- Server-side validation on all inputs
- Check for duplicate usernames
- Verify book exists before creating issue
- Check available quantity before issuing
- **File**: [books/views.py](books/views.py#L46-L80)

#### 5. **Session Management**
- Secure session storage
- Auto-logout on browser close (configurable)
- CSRF token rotation after login
- Prevents session hijacking
- **File**: [core/settings.py](core/settings.py)

---

## User Workflows

### **Student Workflow**
1. Visit homepage (`/`)
2. Browse books or search for specific book
3. Login via `/login/` if not authenticated
4. Click "Request" button on desired book
5. View pending requests on `/accounts/my-books/`
6. Wait for staff approval
7. Once approved, book status shows "Issued"
8. Return book to library (checked by staff)
9. Status changes to "Returned"

### **Staff/Admin Workflow**
1. Login as staff user
2. Navigate to `/dashboard/`
3. View pending requests in "Pending Book Requests" section
4. Click "Accept" to approve and issue book
5. Book availability decreases automatically
6. Monitor "Issued" tab for tracking
7. Check "Overdue" tab for late returns
8. Click "Return" to process returns
9. View "Returned" tab for completed transactions

### **Admin Setup Workflow**
1. Create superuser account
2. Add books via `/admin/` interface
3. Create students and assign to users
4. Configure book quantities
5. Monitor system via dashboard

---

## API Endpoints Summary

| Method | URL | Purpose | Auth Required |
|--------|-----|---------|---|
| GET | `/` | Home page & book catalog | No |
| GET | `/login/` | Login page | No |
| POST | `/login/` | Process login | No |
| GET | `/accounts/signup/` | Signup page | No |
| POST | `/accounts/signup/` | Create user account | No |
| GET | `/logout/` | Logout (redirect) | Yes |
| POST | `/request-book/` | Request a book | Yes |
| GET | `/accounts/my-books/` | View user's issues | Yes |
| GET | `/dashboard/` | Staff dashboard | Staff |
| POST | `/dashboard/accept-issue/<id>/` | Issue book to student | Staff |
| POST | `/dashboard/return-issue/<id>/` | Accept book return | Staff |
| GET | `/admin/` | Django admin panel | Admin |

---

## Key Implementation Details

### Search Implementation
```python
# Query books by title, author, or category
books = Book.objects.filter(
    Q(title__icontains=query) |
    Q(author__name__icontains=query) |
    Q(category__icontains=query)
)
```

### Book Status Tracking
```python
# Get student's active issues
issues = Issue.objects.filter(
    student=request.user.student,
    status__in=['requested', 'issued']
)

# Build status map
for issue in issues:
    book_status[issue.book.id] = issue.status
```

### Issue Status Flow
```
Requested (user clicks request)
    ↓
Issued (staff clicks accept)
    ↓
Returned (staff clicks return)
    OR
Overdue (return_date passes)
```

### Fine Calculation
```
if return_date < today:
    days_late = today - return_date
    fine = days_late * 10  # Rs. 10 per day
```

---

## Testing Scenarios

### Test Case 1: New Student Registration
1. Click "Signup" on home page
2. Fill in all fields
3. Verify passwords match
4. Create account
5. Auto-redirected to home
6. Logged in status shown

### Test Case 2: Book Request
1. Login as student
2. Search for available book
3. Click "Request"
4. See "Requested" badge on book
5. Check `/accounts/my-books/`
6. View pending status

### Test Case 3: Staff Approval & Issuance
1. Login as admin
2. Go to `/dashboard/`
3. View pending requests
4. Click "Accept" on request
5. Issue date set to today
6. Return date set to 14 days
7. Book quantity decreases
8. Issue moves to "Issued" tab

### Test Case 4: Book Return
1. In dashboard, go to "Issued" tab
2. Click "Return" button
3. Status changes to "Returned"
4. Book quantity increases
5. Issue moves to "Returned" tab

### Test Case 5: Overdue Tracking
1. Set return_date in past for any issue
2. Check "Overdue" tab in dashboard
3. Overdue books highlighted in red
4. Shows days overdue
5. Staff can still process return

---

## Performance Optimizations

### Database Queries
- **select_related()**: Fetch related objects in single query
- **Annotation**: Calculate counts on database level
- **Indexing**: Foreign key fields indexed automatically
- **Example**:
```python
issues = Issue.objects.select_related('book', 'student__user')
```

### Frontend Optimization
- **CDN**: Tailwind CSS and Font Awesome via CDN
- **Minification**: Already minified via CDN
- **Lazy Loading**: Images load on demand
- **Caching**: Browser caches static assets

---

## Error Handling

### User Errors
- Duplicate username → Show error, redirect to signup
- Duplicate book request → Show info message
- Missing student profile → Show error, redirect to home
- Book out of stock → Show error on accept_issue

### System Errors
- Book not found → 404 page
- Issue not found → 404 page
- Database errors → 500 error page
- Missing csrf token → 403 Forbidden

---

## Files & Line References

### Views
- [books/views.py](books/views.py) - Book browsing and requests
- [accounts/views.py](accounts/views.py) - User registration and login
- [issues/views.py](issues/views.py) - Issue viewing
- [dashboard/views.py](dashboard/views.py) - Staff dashboard

### Templates
- [templates/base.html](templates/base.html) - Master layout
- [templates/books/home.html](templates/books/home.html) - Book catalog
- [templates/accounts/login.html](templates/accounts/login.html) - Login form
- [templates/accounts/signup.html](templates/accounts/signup.html) - Registration
- [templates/accounts/my_issues.html](templates/accounts/my_issues.html) - Student issues
- [templates/dashboard/dashboard.html](templates/dashboard/dashboard.html) - Admin dashboard

### Models
- [books/models.py](books/models.py) - Book & Author models
- [accounts/models.py](accounts/models.py) - Student model
- [issues/models.py](issues/models.py) - Issue model
- [fines/models.py](fines/models.py) - Fine model

### Configuration
- [core/settings.py](core/settings.py) - Django settings
- [core/urls.py](core/urls.py) - URL routing
- Various app urls.py files - App-specific routing

---

## Future Enhancements

1. **Notification System**: Email notifications for approvals
2. **Book Images**: Upload and display book covers
3. **Renewal System**: Allow students to renew books
4. **Rating System**: Students rate books
5. **Advanced Reports**: Export data to CSV/PDF
6. **Multi-language Support**: Internationalization
7. **Mobile App**: React Native/Flutter app
8. **Payment Integration**: Online fine payment
9. **SMS Notifications**: Send SMS to students
10. **Barcode System**: Scan barcodes for quick issuance

---

## Conclusion

This LMS system provides a complete solution for library management with:
- ✅ Modern, responsive UI with Tailwind CSS
- ✅ Secure authentication and authorization
- ✅ Efficient database design with proper relationships
- ✅ Complete CRUD operations for all entities
- ✅ Real-time inventory management
- ✅ Staff dashboard with analytics
- ✅ Smooth user workflows
- ✅ Error handling and validation
- ✅ CSRF protection and security measures

The system is production-ready with proper structure, documentation, and best practices.

---

**Project Status**: ✅ Complete and Functional
**Last Updated**: January 30, 2026
**Version**: 1.0

