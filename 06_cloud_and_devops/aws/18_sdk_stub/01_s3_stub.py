"""Offline AWS SDK test: response handling and exact request expectations."""
def main():
    import boto3
    from botocore.stub import Stubber
    from botocore.exceptions import ClientError
    # Synthetic credentials, no credential discovery or real request.
    client = boto3.client("s3",region_name="us-east-1",
                          aws_access_key_id="synthetic",aws_secret_access_key="synthetic")
    with Stubber(client) as stub:
        params = {"Bucket":"mpython-example","Prefix":"reports/"}
        stub.add_response("list_objects_v2",
                          {"IsTruncated":False,"Contents":[{"Key":"reports/demo.json"}]},
                          params)
        result = client.list_objects_v2(**params)
        assert [row["Key"] for row in result["Contents"]] == ["reports/demo.json"]
        stub.add_client_error("head_object",service_error_code="404",
                              http_status_code=404,
                              expected_params={"Bucket":"mpython-example","Key":"missing"})
        try:
            client.head_object(Bucket="mpython-example",Key="missing")
        except ClientError as error:
            assert error.response["Error"]["Code"] == "404"
        else:
            raise AssertionError("Expected service error")
        stub.assert_no_pending_responses()
    client.close()
    print("AWS SDK stub checks passed (no network)")

if __name__ == "__main__":
    main()
