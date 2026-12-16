class Mashina:
    def __init__(self,nomi, rangi, narxi):
        self.nomi = nomi
        self.rangi = rangi
        self.narxi = narxi

    def get_malumot(self):
        print(f"nomi {self.nomi}")
        print(f"rangi {self.rangi}")
        print(f"narxi {self.narxi}")

nexia=Mashina("Nexia","Rangi","Narxi")
cobalt=Mashina("Cobalt","Rangi","Narxi")
nexia.get_malumot()
