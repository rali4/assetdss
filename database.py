import sqlite3

conn = sqlite3.connect("asset_dss.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS role (
    roleId INTEGER PRIMARY KEY AUTOINCREMENT,
    roleName TEXT NOT NULL,
    chargingRate REAL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS staff (
    staffId INTEGER PRIMARY KEY AUTOINCREMENT,
    fullName TEXT,
    email TEXT,
    phone TEXT,
    address TEXT,
    username TEXT UNIQUE,
    password TEXT,
    status TEXT,
    roleId INTEGER,
    FOREIGN KEY(roleId) REFERENCES role(roleId)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS asset_category (
    categoryId INTEGER PRIMARY KEY AUTOINCREMENT,
    categoryName TEXT,
    categoryDescription TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS asset (
    assetId INTEGER PRIMARY KEY AUTOINCREMENT,
    assetName TEXT,
    description TEXT,
    purchaseDate TEXT,
    purchaseValue REAL,
    currentStatus TEXT,
    staffId INTEGER,
    categoryId INTEGER,
    FOREIGN KEY(staffId) REFERENCES staff(staffId),
    FOREIGN KEY(categoryId) REFERENCES asset_category(categoryId)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS asset_assessment (
    assessmentId INTEGER PRIMARY KEY AUTOINCREMENT,
    assetId INTEGER,
    staffId INTEGER,
    assessmentDate TEXT,
    currentValue REAL,
    remarks TEXT,
    FOREIGN KEY(assetId) REFERENCES asset(assetId),
    FOREIGN KEY(staffId) REFERENCES staff(staffId)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS maintenance_record (
    maintenanceId INTEGER PRIMARY KEY AUTOINCREMENT,
    assetId INTEGER,
    maintenanceDate TEXT,
    maintenanceType TEXT,
    maintenanceStatus TEXT,
    notes TEXT,
    internalStaffId INTEGER,
    externalCompanyId INTEGER,
    FOREIGN KEY(assetId) REFERENCES asset(assetId)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS ml_prediction (
    predictionId INTEGER PRIMARY KEY AUTOINCREMENT,
    assetId INTEGER,
    predictedValue REAL,
    maintenanceRisk REAL,
    predictionDate TEXT,
    modelVersion TEXT,
    FOREIGN KEY(assetId) REFERENCES asset(assetId)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS sale_recommendation (
    recommendationId INTEGER PRIMARY KEY AUTOINCREMENT,
    assetId INTEGER,
    predictionId INTEGER,
    recommendationType TEXT,
    reason TEXT,
    generatedDate TEXT,
    FOREIGN KEY(assetId) REFERENCES asset(assetId),
    FOREIGN KEY(predictionId) REFERENCES ml_prediction(predictionId)
)
""")

# Sample login user
cursor.execute("""
INSERT OR IGNORE INTO role (roleId, roleName, chargingRate)
VALUES (1, 'Admin', 50.00)
""")

cursor.execute("""
INSERT OR IGNORE INTO staff (staffId, fullName, email, phone, address, username, password, status, roleId)
VALUES (1, 'System Admin', 'admin@company.com', '0000000000', 'Head Office', 'admin', 'admin123', 'Active', 1)
""")

conn.commit()
conn.close()

print("Database created successfully.")