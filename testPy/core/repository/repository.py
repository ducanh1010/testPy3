class BaseRepository:
    model = None

    def get_by_id(self, id):
        if not self.model:
            raise ValueError("Model is not defined in repository")
        return self.model.objects.filter(id=id).first()

    def get_by_uid(self, uid):
        if not self.model:
            raise ValueError("Model is not defined in repository")
        return self.model.objects.filter(uid=uid).first()

    def create(self, **kwargs):
        if not self.model:
            raise ValueError("Model is not defined in repository")
        return self.model.objects.create(**kwargs)

    def update(self, instance, **kwargs):
        for key, value in kwargs.items():
            setattr(instance, key, value)
        instance.save()
        return instance

    def delete(self, instance):
        instance.delete()

    def filter(self, **kwargs):
        return self.model.objects.filter(**kwargs)