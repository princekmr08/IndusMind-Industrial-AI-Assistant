import re


class EntityExtractor:

    @staticmethod
    def extract(text):

        entities = []

        pumps = re.findall(

            r"Pump\s+[A-Za-z0-9]+",

            text

        )

        bearings = re.findall(

            r"Bearing",

            text

        )

        abb = re.findall(

            r"ABB",

            text

        )

        wear = re.findall(

            r"Wear",

            text,

            re.IGNORECASE

        )

        for pump in pumps:

            entities.append(

                {

                    "pump": pump

                }

            )

        if abb:

            entities.append(

                {

                    "manufacturer":"ABB"

                }

            )

        if bearings:

            entities.append(

                {

                    "component":"Bearing"

                }

            )

        if wear:

            entities.append(

                {

                    "failure":"Wear"

                }

            )

        return entities