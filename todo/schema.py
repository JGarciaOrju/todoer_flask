instructions = [
    'SET FOREIGN_KEY_CHECKS = 0;',
    'DROP TABLE IF EXISTS todo;',
    'DROP TABLE IF EXISTS user;',
    'SET FOREIGN_KEY_CHECKS = 1;',
    """
    CREATE TABLE user (
        id INT PRIMARY KEY AUTO_INCREMENT,
        username VARCHAR(50) UNIQUE NOT NULL,
        password VARCHAR(300) NOT NULL
    ) ENGINE=InnoDB
    """,
    """
    CREATE TABLE todo (
        id INT PRIMARY KEY AUTO_INCREMENT,
        created_by INT NOT NULL,
        created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
        description TEXT NOT NULL,
        completed TINYINT(1) NOT NULL DEFAULT 0,
        FOREIGN KEY (created_by) REFERENCES user(id)
    ) ENGINE=InnoDB
    """
]
