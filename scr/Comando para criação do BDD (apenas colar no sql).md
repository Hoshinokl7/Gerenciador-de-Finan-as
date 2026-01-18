

CREATE DATABASE IF NOT EXISTS gerenciador\_financeiro;

USE gerenciador\_financeiro;





CREATE TABLE IF NOT EXISTS usuarios (

  id INT AUTO\_INCREMENT PRIMARY KEY,

  nome VARCHAR(100) NOT NULL,

  email VARCHAR(100) UNIQUE NOT NULL,

  senha VARCHAR(100) NOT NULL

) ENGINE=InnoDB;





CREATE TABLE IF NOT EXISTS transacoes (

  id INT AUTO\_INCREMENT PRIMARY KEY,

  usuario\_id INT NOT NULL,

  tipo ENUM('Depósito', 'Despesa') NOT NULL,

  valor DECIMAL(10,2) NOT NULL,

  descricao VARCHAR(255),

  data TIMESTAMP DEFAULT CURRENT\_TIMESTAMP,

 



  CONSTRAINT fk\_transacoes\_usuario

    FOREIGN KEY (usuario\_id)

    REFERENCES usuarios(id)

    ON DELETE CASCADE

    ON UPDATE CASCADE

) ENGINE=InnoDB;

