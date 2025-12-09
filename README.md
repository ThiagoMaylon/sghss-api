# SGHSS – Sistema de Gestão Hospitalar e de Serviços de Saúde  
### API em Django + Django REST Framework

Este projeto foi desenvolvido como parte da atividade prática multidisciplinar da UNINTER.  
O objetivo é implementar uma **API funcional** que represente um sistema hospitalar simples, com:

- **Pacientes**
- **Médicos**
- **Consultas**

O projeto utiliza **Django 6** e **Django REST Framework**, com banco **SQLite**, seguindo o estudo de caso do SGHSS.

---

# 📌 Objetivos do Sistema

A API permite:

- Cadastrar pacientes  
- Cadastrar médicos  
- Agendar consultas  
- Atualizar registros  
- Listar dados  
- Excluir informações  
- Validar agendamentos (sem permitir datas no passado)

Tudo isso representado em endpoints REST padronizados.

---

# 🏗 Arquitetura do Projeto

A estrutura segue o padrão do Django:

SGHSS/
│ manage.py
│ requirements.txt
│ .gitignore
│
├── hospital_api/
│ ├── settings.py
│ ├── urls.py
│ ├── wsgi.py
│ └── init.py
│
└── pacientes/
├── admin.py
├── apps.py
├── models.py
├── serializers.py
├── views.py
├── urls.py
├── tests.py
└── migrations/