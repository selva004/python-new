{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "619ca3b2-b16c-4e8a-9c7b-8ca92fa95c1f",
   "metadata": {},
   "outputs": [],
   "source": [
    "   with open(\"tiger.png\", \"rb\")as file:\n",
    "        image=file.read()\n",
    "        with open(\"natural.png\", \"wb\")as new_image:\n",
    "            new_image.write(image)\n",
    "        "
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.17"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
