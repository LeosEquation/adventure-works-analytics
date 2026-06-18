def basic_profile(df):

    print(df.info())

    print(df.isna().sum())

    print(df.describe(include="all"))