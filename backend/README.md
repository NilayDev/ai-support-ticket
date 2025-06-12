# Laravel AI-Powered Support Ticket System

This project is a Laravel-based AI-powered support ticket system that uses OpenAI to classify tickets and generate replies. It uses **MongoDB** as the database.

---

## Table of Contents

- [Features](#features)
- [Requirements](#requirements)
- [Installation](#installation)
- [MongoDB Setup](#mongodb-setup)
- [Configure Laravel](#configure-laravel)
- [Running the API](#running-the-api)
- [Testing](#testing)
- [Usage](#usage)
- [Troubleshooting](#troubleshooting)

---

## Features

- AI-powered ticket classification and response generation via OpenAI API
- MongoDB as a NoSQL database backend
- REST API endpoints to create support tickets
- Unit tests for core functionality

---

## Requirements

- PHP 8.2 or higher
- Composer
- MongoDB (local or cloud)
- Laravel 12
- OpenAI API Key
- Postman for testing

---

## Installation

1. Clone the repository:

    ```bash
    git clone https://github.com/NilayDev/ai-support-ticket-classifier.git
    ```

    ```bash
    cd ai-support-ticket-classifier/backend
    ```

2. Install dependencies:

   ```bash
   composer install
   ```

3. Copy .env.example to .env:

   ```bash
   cp .env.example .env
   ```

4. Generate application key:

   ```bash
   php artisan key:generate
   ```

5. Add OpenAI Credential in ```.env``` file:

    ```bash
    OPENAI_API_KEY='YOUR_OPENAI_API_KEY'
    OPENAI_MODEL_ID='YOUR_OPENAI_MODEL_ID'
    ```

## MongoDB Setup

1. Install MongoDB PHP extension
    * Download the [MongoDB PHP extension DLL](https://pecl.php.net/package/mongodb) matching your PHP version and architecture.

    * Copy the ```php_mongodb.dll``` to your PHP ```ext``` directory.

    * Enable the extension in your ```php.ini```:
        ```
        extension=mongodb
        ```

    * Restart your web server or PHP process.
    * Verify installation:
        ```
        php -m | grep mongodb
        ```

2. Configure Laravel MongoDB connection

    * In ```.env```, set:
        ```
        DB_CONNECTION=mongodb
        DB_HOST=localhost
        DB_PORT=27017
        DB_DATABASE=your_database_name
        DB_USERNAME=
        DB_PASSWORD=
        ```

## Running the API

1. Start Laravel server:

    ```bash
    php artisan serve
    ```

2. Use Postman to test API endpoints:
    
    * POST ```/api/tickets```

    * Body (Json) : 

        ```
        {
            "ticket_text": "My internet connection is slow"
        }
        ```

    * Response contains ticket_id, category, and AI-generated reply.

## Testing

1. Run unit tests with:

    ```bash
    php artisan test
    ```
2. Tests cover API endpoints and core logic like ticket classification and reply generation.

## Usage

* Submit support tickets via API.

* AI classifies the ticket and generates a reply.

* Tickets are stored in MongoDB.

* Retrieve tickets via API or directly from MongoDB.

## Troubleshooting

* MongoDB extension missing: Make sure the ```php_mongodb.dll``` is installed and enabled.

* Connection errors: Check ```.env``` config matches your MongoDB setup.

* API errors: Confirm OpenAI API key is set correctly in ```.env```.