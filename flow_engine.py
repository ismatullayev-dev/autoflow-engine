from flow_steps import transform

def execute(text, steps):
    history = []
    for index,step in enumerate(steps,1):
        try:
            text = transform(text,step)
        except (ValueError,KeyError,TypeError) as error:
            raise ValueError(f"Step {index}: {error}") from error
        history.append({"step":index,"type":step["type"],"characters":len(text)})
    return text,history
