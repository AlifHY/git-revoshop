# RevoShop Database

A PostgreSQL database for **RevoShop**, designed to manage and store user, product, and order data efficiently.

## Description

The RevoShop Database is a PostgreSQL-based database system that serves as a centralized data repository for the RevoShop application. It provides a structured way to store, manage, and retrieve user, product, and order information.

## Features

This repository contains the following SQL scripts:

| File | Description |
|---|---|
| `schema.sql` | Contains SQL statements for creating the database tables and defining their structure. |
| `seed.sql` | Contains SQL statements for inserting initial or sample data into the tables. |
| `queries.sql` | Contains SQL queries for retrieving and displaying data from the database. |

## Prerequisites

Before setting up the database, make sure you have installed:

- PostgreSQL
- pgAdmin 4

## Installation and Usage

Follow these steps to set up and use the RevoShop database.

### 1. Clone the Repository

Clone this repository to your local machine:

```bash
git clone https://github.com/AlifHY/git-revoshop.git
```

### 2. Create a Database

1. Open **pgAdmin 4**.
2. Connect to your local PostgreSQL server.
3. Create a new database.
4. Set the database name to `db_revoshop`.

### 3. Create the Database Tables

1. Select the `db_revoshop` database.
2. Open **Query Tool**.
3. Open the `schema.sql` file.
4. Copy its contents into Query Tool and execute the SQL script.

This script will create the required database tables and structures.

### 4. Insert Initial Data

1. Open the `seed.sql` file.
2. Copy its contents into Query Tool.
3. Execute the SQL script to populate the tables with initial data.

### 5. Execute Database Queries

1. Open the `queries.sql` file.
2. Copy its contents into Query Tool.
3. Execute the SQL queries to retrieve and display the database records.

### 6. Database Ready

The RevoShop database is now set up and ready to use.

You can explore the available data and execute additional SQL queries using pgAdmin 4.

---

**Technology:** PostgreSQL  
**Database Management Tool:** pgAdmin 4
