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

## 🧍‍♂️ Pacientes
| Método | Endpoint               | Descrição                |
| ------ | ---------------------- | ------------------------ |
| GET    | `/api/pacientes/`      | Lista todos os pacientes |
| POST   | `/api/pacientes/`      | Cria um novo paciente    |
| GET    | `/api/pacientes/{id}/` | Detalha um paciente      |
| PUT    | `/api/pacientes/{id}/` | Atualiza dados           |
| PATCH  | `/api/pacientes/{id}/` | Atualiza parcialmente    |
| DELETE | `/api/pacientes/{id}/` | Remove paciente          |

## 🩺 Médicos
| Método | Endpoint             | Descrição             |
| ------ | -------------------- | --------------------- |
| GET    | `/api/medicos/`      | Lista médicos         |
| POST   | `/api/medicos/`      | Cria médico           |
| GET    | `/api/medicos/{id}/` | Detalha médico        |
| PUT    | `/api/medicos/{id}/` | Atualiza              |
| PATCH  | `/api/medicos/{id}/` | Atualiza parcialmente |
| DELETE | `/api/medicos/{id}/` | Remove médico         |

### 🗓 Consultas
| Método | Endpoint               | Descrição             |
| ------ | ---------------------- | --------------------- |
| GET    | `/api/consultas/`      | Lista consultas       |
| POST   | `/api/consultas/`      | Agenda consulta       |
| GET    | `/api/consultas/{id}/` | Detalha consulta      |
| PUT    | `/api/consultas/{id}/` | Atualiza              |
| PATCH  | `/api/consultas/{id}/` | Atualiza parcialmente |
| DELETE | `/api/consultas/{id}/` | Cancela consulta      |

## 🚀 Como Rodar o Projeto Localmente
1. Clonar o repositório
``` bash
git clone https://github.com/ThiagoMaylon/sghss-api
cd sghss-api 
```
2. Criar e ativar o ambiente virtual

Windows:
``` bash
python -m venv .venv
.venv\Scripts\activate
```
Linux/Mac:
``` bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Instalar as dependências
```bash
pip install -r requirements.txt

```
4. Criar o banco e aplicar as migrations
```bash
python manage.py makemigrations
python manage.py migrate

```
5. Rodar o servidor
``` bash
python manage.py runserver

```
