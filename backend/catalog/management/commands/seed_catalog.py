from django.core.management.base import BaseCommand
from catalog.models import Product
ITEMS=[
('Eames Lounge Chair & Ottoman','Vitra','Seating','Charles & Ray Eames','1956','8759','https://media.fds.fi/product_additional/2000/77962_Lounge-Chair-Ottoman_master.jpg','A sculptural lounge chair pairing molded wood shells with generous leather upholstery. A modern classic designed for long-form comfort.'),
('Eames Plastic Side Chair DSR','Vitra','Seating','Charles & Ray Eames','1950','290','https://media.johnlewiscontent.com/i/JohnLewis/234298545?%24background-off-white%24=&fmt=auto','A molded shell chair with a wire base, balancing a light visual footprint with everyday utility.'),
('Fiber Armchair','Muuto','Seating','Iskos-Berlin','2014','309','https://hauslondon.com/cdn/shop/products/Fiber-armchair-wood-base-dusty-green-concept-Muuto-org.jpg','A contemporary shell chair made with a blend of recycled plastic and wood fibers.'),
('Occasional Table LTR','Vitra','Tables','Charles & Ray Eames','1950','295','https://www.designville.sk/data/images/img-large/6/64766.jpg','A compact occasional table with a slender wire base and a simple, versatile top.'),
('IC Lights Table 1','Flos','Lighting','Michael Anastassiades','2014','545','https://media.royaldesign.com/11/flos-ic-lights-t1-table-lamp-low-15?quality=80&w=800','A balanced glass sphere and metal stem create a calm, graphic lighting object.'),
('About A Chair AAC 22','HAY','Seating','Hee Welling','2010','267','https://cdn.webshopapp.com/shops/244132/files/413883022/aac-22-eco-eco-w-hite-shell-wb-lacquer-oak-base.jpg','A versatile chair with a gently curved shell and a clean, architectural base.')
]
class Command(BaseCommand):
    help='Load curated furniture and lighting catalogue'
    def handle(self,*args,**kwargs):
        for i,(name,brand,cat,designer,year,price,image,desc) in enumerate(ITEMS):
            Product.objects.update_or_create(name=name,defaults={'brand':brand,'category':cat,'designer':designer,'year':year,'price':price,'currency':'EUR','image':image,'description':desc,'featured':i<3})
        self.stdout.write(self.style.SUCCESS(f'Loaded {len(ITEMS)} catalogue products.'))

