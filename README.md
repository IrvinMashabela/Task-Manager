# Task Manager

A Python-based task management system for small businesses to manage tasks assigned to team members. This program allows for user registration, task assignment, task tracking, and administrative functions.

## Features

### User Management
- **User Authentication**: Secure login system with username and password validation
- **User Registration**: Admin-only user registration capability
- **Role-Based Access**: Different menu options for admin vs. regular users

### Task Management
- **Task Creation**: Add new tasks with assignment, description, and due dates
- **Task Viewing**:
  - View all tasks (admin only)
  - View my tasks (user-specific)
  - View completed tasks (admin only)
- **Task Tracking**: Monitor task completion status and due dates
- **Task Deletion**: Admin-only task deletion capability

### Administrative Functions (Admin Only)
- User registration
- View completed tasks
- Delete tasks
- View all tasks

## File Structure

The program works with two text files:

### `user.txt`
Stores user credentials in the format:
