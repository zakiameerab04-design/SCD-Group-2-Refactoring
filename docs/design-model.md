# Refactored UML Class Diagram

```mermaid
classDiagram
    class Parrot {
        <<abstract>>
        +get_speed()* float
        +get_cry()* str
        #_get_base_speed() float
    }

    class EuropeanParrot {
        +get_speed() float
        +get_cry() str
    }

    class AfricanParrot {
        -int _number_of_coconuts
        -_get_load_factor() float
        +get_speed() float
        +get_cry() str
    }

    class NorwegianBlueParrot {
        -float _voltage
        -bool _is_nailed
        -_get_base_speed_with_voltage() float
        +get_speed() float
        +get_cry() str
    }

    Parrot <|-- EuropeanParrot
    Parrot <|-- AfricanParrot
    Parrot <|-- NorwegianBlueParrot
