FROM python:latest

# Linux package manager
RUN apt-get update
# Python3
RUN apt-get install -y python3
# Python package manager
RUN pip3 install --upgrade pip

# Working directory
WORKDIR /usr/server

# Dependencies
COPY requirements.txt ./

RUN pip install --no-cache-dir --upgrade pip \
  && pip install --no-cache-dir -r requirements.txt


COPY . .

ENV PATH="${PATH}:/usr/local/bin/gunicorn"

EXPOSE 5000

#CMD ["/bin/bash"]
CMD ["gunicorn", "-w", "2", "-b", "0.0.0.0:5000", "app:app"]
