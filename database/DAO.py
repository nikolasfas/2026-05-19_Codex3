from database.DB_connect import DBConnect
from model.genre import Genre


class DAO():
    @staticmethod
    def getAllYears():
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)

        query = """
                    select distinct year(InvoiceDate)
                    from invoice i """

        cursor.execute(query)
        res = []
        for row in cursor:
            res.append(row["InvoiceDate"])

        cursor.close()
        conn.close()
        return res

    @staticmethod
    def getAllGenres(year, S):
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)

        query = """select t.GenreId , g.Name ,sum(i2.Quantity) as Quantity
                    from invoice i , invoiceline i2 , track t , genre g 
                    where i.InvoiceId = i2.InvoiceId 
                    and i2.TrackId = t.TrackId 
                    and t.GenreId = g.GenreId 
                    and year(i.InvoiceDate) = %s
                    group by t.GenreId 
                    having sum(i2.Quantity)>= %s"""

        cursor.execute(query, (year, S,))
        res = []
        for row in cursor:
            res.append(Genre(**row))

        cursor.close()
        conn.close()
        return res

    @staticmethod
    def getAllInvoices(year, GenreId):
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)

        query = """select distinct i.InvoiceId 
                    from invoice i , invoiceline i2 , track t 
                    where i.InvoiceId = i2.InvoiceId 
                    and i2.TrackId = t.TrackId 
                    and year(i.InvoiceDate) = %s
                    and t.GenreId = %s"""

        cursor.execute(query, (year, GenreId,))
        res = []
        for row in cursor:
            res.append(row["InvoiceId"])

        cursor.close()
        conn.close()
        return res

