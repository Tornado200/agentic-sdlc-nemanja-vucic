IMAGE := mars-rover

.PHONY: build test demo run clean

build:
	docker build -t $(IMAGE) .

test: build
	docker run --rm $(IMAGE)

demo: build
	docker run --rm $(IMAGE) python -m mars_rover --commands "LMLMLMLMM" --position "1 2 N" --grid "5 5"

run: demo

clean:
	docker image rm $(IMAGE) 2>/dev/null || true
