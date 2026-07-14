async function loadComponent(
    elementId,
    componentPath
){

    const response =
        await fetch(componentPath);

    const html =
        await response.text();

    document
        .getElementById(elementId)
        .innerHTML = html;

}