"""Descarga y filtra precios oficiales de almacenamiento de objetos (AWS S3 y Azure Blob).
Uso: mkdir -p /tmp/pr && cd /tmp/pr && python3 -I /ruta/tools/precios/s3_aws_azure.py
Fuentes (JSON publico, sin autenticacion; el shell las alcanza con curl, WebFetch no sirve):
 - AWS: https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonS3/current/index.json  (publicationDate dentro del JSON)
 - Azure: https://prices.azure.com/api/retail/prices?$filter=...  (filtro por serviceName, armRegionName, skuName, productName)
Region de referencia: US East (N. Virginia) / eastus. Google Cloud Storage: la pagina https://cloud.google.com/storage/pricing
muestra GiB-hora (x730 = GiB-mes); leerla con WebFetch y verificar el mapeo de columnas.
"""
import json, subprocess, urllib.parse
def curl(url, out):
    subprocess.run(["curl","-s","-m","120","-o",out,url],check=True)
for s in ["Hot LRS","Cool LRS","Cold LRS","Archive LRS"]:
    q="serviceName eq 'Storage' and armRegionName eq 'eastus' and skuName eq '%s' and productName eq 'General Block Blob v2'"%s
    curl("https://prices.azure.com/api/retail/prices?$filter="+urllib.parse.quote(q), "az_%s.json"%s.replace(" ","_"))
    for i in json.load(open("az_%s.json"%s.replace(" ","_")))["Items"]:
        print("AZ",i["skuName"],i["meterName"],i["retailPrice"],i["unitOfMeasure"],"tier>=",i["tierMinimumUnits"],i["effectiveStartDate"][:10])
curl("https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonS3/current/index.json","aws_s3.json")
d=json.load(open("aws_s3.json")); print("AWS publicationDate",d["publicationDate"])
for sku,p in d["products"].items():
    a=p.get("attributes",{})
    if a.get("location")!="US East (N. Virginia)": continue
    for t in d["terms"]["OnDemand"].get(sku,{}).values():
        for pd in t["priceDimensions"].values():
            if pd["unit"] in("GB-Mo","GB","Requests","Objects"):
                print("AWS",a.get("usagetype"),a.get("volumeType"),pd["beginRange"],pd["endRange"],pd["unit"],pd["pricePerUnit"]["USD"],pd["description"][:80])
