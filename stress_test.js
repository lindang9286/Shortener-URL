import http from 'k6/http';
import { check, sleep } from 'k6';

export let options = {
  stages: [
    { duration: '10s', target: 500 },   // ramp up
    { duration: '20s', target: 500 },   // sustain
    { duration: '10s', target: 0 },    // ramp down
  ],
};

export default function () {

  // 70% redirect traffic
  if (Math.random() < 0.7) {
    const res = http.get(
  'http://localhost:8000/v1/urls/gKprNpqR',
  { redirects: 0 }
);

check(res, {
  'redirect status is 307': (r) => r.status === 307,
});
  }

  // 30% create short url
  else {
    const payload = JSON.stringify({
      long_url: "https://example.com/" + Math.random(),
    });

    const params = {
      headers: {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
      },
    };

    const res = http.post(
      'http://localhost:8000/v1/urls',
      payload,
      params
    );

    check(res, {
      'create url success': (r) => r.status === 200 || r.status === 201,
    });
  }

  sleep(1);
}
