from fastapi import FastAPI


app = FastAPI()
tickets= []
@app.get("/tickets")
def list_tickets():
	return list_tickets

@app.post("/tickets", status_code=201)
def create_ticket(title : str):
	ticket = {"id" : len(tickets)+1 , "title" : title}
	tickets.append(ticket)
	return ticket

