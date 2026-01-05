# Agenda de Contatos

Projeto desenvolvido com **Python e Django** para gerenciamento de contatos, com autenticação de usuários e controle de permissões.

---

## ✨ Funcionalidades
- CRUD completo de contatos
- Upload e exibição de fotos dos contatos
- Organização por categorias
- Pesquisa, filtros e paginação
- Autenticação (cadastro, login e logout)
- Cada contato pertence a um usuário
- Apenas o proprietário pode editar ou excluir seus contatos
- Painel administrativo customizado

---

## 🧰 Tecnologias Utilizadas
- Python
- Django
- SQLite
- HTML5
- CSS3
- Pillow

---

## 🚀 Como executar o projeto

### 1. Clone o repositório
```
git clone https://github.com/deboracmg/Project-Agenda.git
```

### 2. Crie e ative o ambiente virtual
```
python -m venv venv
venv\Scripts\activate
```

### 3. Instale as dependências
```
pip install -r requirements.txt
```

### 4. Aplique as migrações
```
python manage.py migrate
```

### 5. Crie um superusuário
```
python manage.py createsuperuser
```

### 6. Gere cadastros fakes (opcional)
```
pip install faker
python utils/create_contacts.py
```

### 7. Execute o servidor
```
python manage.py runserver
```

### 8. Acesse a aplicação
```
http://127.0.0.1:8000/ ou http://127.0.0.1:8000/admin
```


