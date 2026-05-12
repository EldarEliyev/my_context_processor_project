from .models import Animal


def animal_info(request):
    
    animal = Animal.objects.first()

    if not animal:
        return {"animal_info": None}

    return {
        "animal_info": {
            "name":       animal.name,
            "species":    animal.species,
            "birth_date": animal.birth_date,
            "weight":     animal.weight,
        }
    }