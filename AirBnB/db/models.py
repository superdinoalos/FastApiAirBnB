from datetime import datetime, date
from sqlalchemy import Integer, String, Enum, DateTime, DECIMAL, Text, ForeignKey, Column, Table, Date
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import Optional, List
from sqlalchemy.ext.declarative import declarative_base
from enum import Enum as PyEnum
from decimal import Decimal


Base = declarative_base()


property_amenity = Table(
    'property_amenity',
    Base.metadata,
    Column('property_id', ForeignKey('property.id'), primary_key=True),
    Column('amenity_id', ForeignKey('amenity.id'), primary_key=True)
)




class RoleChoices(str, PyEnum):

    guest = 'guest'
    host = 'host'
    admin = 'admin'


class PropertyTypeChoices(str, PyEnum):

    apartment = 'apartment'
    house = 'house'
    studio = 'studio'


class PropertyRuleChoices(str, PyEnum):

    no_smoking = 'no_smoking'
    pets_allowed = 'pets_allowed'


class BookingStatusChoices(str, PyEnum):

    pending = 'pending'
    approved = 'approved'
    rejected = 'rejected'
    cancelled = 'cancelled'




class UserProfile(Base):
    __tablename__ = 'userprofile'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    username: Mapped[str] = mapped_column(String(50), unique=True)
    email: Mapped[str] = mapped_column(String, unique=True)
    password: Mapped[str] = mapped_column(String, nullable=False)
    role: Mapped[RoleChoices] = mapped_column(Enum(RoleChoices), default=RoleChoices.guest)
    phone_number: Mapped[Optional[str]] = mapped_column(String(32), nullable=True)
    avatar: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


    properties: Mapped[List['Property']] = relationship('Property', back_populates='owner',
                                                        cascade='all, delete-orphan')
    bookings_as_guest: Mapped[List['Booking']] = relationship('Booking', back_populates='guest',
                                                              cascade='all, delete-orphan')
    reviews: Mapped[List['Review']] = relationship('Review', back_populates='guest', cascade='all, delete-orphan')


class Amenity(Base):

    __tablename__ = 'amenity'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True)
    icon: Mapped[Optional[str]] = mapped_column(String, nullable=True)


    properties: Mapped[List['Property']] = relationship('Property',
                                                        secondary=property_amenity,
                                                        back_populates='amenities')


class Property(Base):

    __tablename__ = 'property'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(Text)

    title_en: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    description_en: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    price_per_night: Mapped[Decimal] = mapped_column(DECIMAL(10, 2))
    city: Mapped[str] = mapped_column(String(50))
    address: Mapped[str] = mapped_column(String(255))
    property_type: Mapped[PropertyTypeChoices] = mapped_column(Enum(PropertyTypeChoices))
    rules: Mapped[List[str]] = mapped_column(
        Text)
    max_guests: Mapped[int] = mapped_column(Integer)
    bedrooms: Mapped[int] = mapped_column(Integer)
    bathrooms: Mapped[int] = mapped_column(Integer)
    is_active: Mapped[bool] = mapped_column(default=True)


    owner_id: Mapped[int] = mapped_column(ForeignKey('userprofile.id'))
    owner: Mapped[UserProfile] = relationship('UserProfile', back_populates='properties')


    images: Mapped[List['Image']] = relationship('Image', back_populates='property', cascade='all, delete-orphan')
    bookings: Mapped[List['Booking']] = relationship('Booking', back_populates='property', cascade='all, delete-orphan')
    reviews: Mapped[List['Review']] = relationship('Review', back_populates='property', cascade='all, delete-orphan')


    amenities: Mapped[List['Amenity']] = relationship('Amenity',
                                                      secondary=property_amenity,
                                                      back_populates='properties')


class Image(Base):

    __tablename__ = 'image'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    url: Mapped[str] = mapped_column(String, nullable=False)
    description: Mapped[Optional[str]] = mapped_column(String, nullable=True)


    property_id: Mapped[int] = mapped_column(ForeignKey('property.id'))
    property: Mapped[Property] = relationship('Property', back_populates='images')


class Booking(Base):
    __tablename__ = 'booking'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    check_in: Mapped[date] = mapped_column(Date)
    check_out: Mapped[date] = mapped_column(Date)
    status: Mapped[BookingStatusChoices] = mapped_column(Enum(BookingStatusChoices),
                                                         default=BookingStatusChoices.pending)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


    property_id: Mapped[int] = mapped_column(ForeignKey('property.id'))
    guest_id: Mapped[int] = mapped_column(ForeignKey('userprofile.id'))


    property: Mapped[Property] = relationship('Property', back_populates='bookings')
    guest: Mapped[UserProfile] = relationship('UserProfile', back_populates='bookings_as_guest')


class Review(Base):
    __tablename__ = 'review'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    rating: Mapped[int] = mapped_column(Integer)  # Рейтинг от 1 до 5
    comment: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


    property_id: Mapped[int] = mapped_column(ForeignKey('property.id'))
    guest_id: Mapped[int] = mapped_column(ForeignKey('userprofile.id'))


    property: Mapped[Property] = relationship('Property', back_populates='reviews')
    guest: Mapped[UserProfile] = relationship('UserProfile', back_populates='reviews')