from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import IrisPredictSerializer
from .services.iris_model import get_model
from .services.iris_model import predict


CLASS_NAMES = ["setosa", "versicolor", "virginica"]


class IrisPredictAPIView(APIView):
    def post(self, request):
        serializer = IrisPredictSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data

        X = [[
            data["sepal_length"],   # 꽃받침 길이
            data["sepal_width"],    # 꽃받침 너비
            data["petal_length"],   # 꽃잎 길이
            data["petal_width"],    # 꽃잎 너비
        ]]

        # model = get_model()
        model_dict = get_model()
        model = model_dict["model"]
        pred = model.predict(X)[0]
        return Response({
            "prediction": int(pred),
            "class_name": CLASS_NAMES[pred]
        })
        
def iris_page(request):
    result = None
    error = None

    if request.method == "POST":
        try:
            features = [
                float(request.POST["sepal_length"]),
                float(request.POST["sepal_width"]),
                float(request.POST["petal_length"]),
                float(request.POST["petal_width"]),
            ]
            pred = predict(features)
            result = {"prediction": pred, "class_name": CLASS_NAMES[pred]}

        except ValueError:
                # float 변환 실패(abc 등) 잡기
                error = "숫자만 입력할 수 있어요. 예: 5.1, 3.5, 1.4, 0.2"
        except KeyError:
                # 필드가 누락된 경우
                error = "입력값이 누락되었습니다. 모든 칸을 채워주세요."
    return render(request, "ml/iris.html", {"result": result})


