{
    "Version":"2017-10-17",
    "Statement":[
        {
            "Effect":"Allow",
            "Action":[
                "s3:GetObject", "s3:PutObject"
            ],
            "Resource":[
                "arn:aws:s3:::mybucket/*"
            ]
        }
    ]
}


// so effect, action and resources are inside the statement array.
//The statement array can have multiple statements, each with its own effect, action, and resource.


{
  "Users": [
    {
      "UserName": "pradip-admin",
      "Groups": ["Admins"],
      "MFA": { "Enabled": true, "Type": "virtual" }
    },
    {
      "UserName": "test-user",
      "Groups": ["Devs", "ReadOnly"],
      "MFA": { "Enabled": false, "Type": null }
    }
  ]
}