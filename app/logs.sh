while true
do
  curl -s http://localhost:8080/payment > /dev/null
  curl -s http://localhost:8080/database > /dev/null
  curl -s http://localhost:8080/timeout > /dev/null
  curl -s http://localhost:8080/retry > /dev/null
  sleep 1
done