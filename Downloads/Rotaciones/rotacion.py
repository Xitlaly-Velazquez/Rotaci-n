import numpy as np

def rot_x(x: float, y: float, z: float, theta: float) -> np.ndarray:
    """
    Rota el vector (x, y, z) alrededor del eje X por un ángulo theta en GRADOS.

    Parameters:
        x (float): Componente X del vector.
        y (float): Componente Y del vector.
        z (float): Componente Z del vector.
        theta (float): Ángulo de rotación en GRADOS.

    Returns:
        numpy.ndarray: Vector rotado con forma [x', y', z'].
    """
    theta = np.deg2rad(theta)  # convertir grados a radianes
    p = np.array([x, y, z], dtype=float)
    c, s = np.cos(theta), np.sin(theta)
    R = np.array([[1.0, 0.0, 0.0],
                  [0.0,  c, -s],
                  [0.0,  s,  c]], dtype=float)
    return R @ p


def rot_y(x: float, y: float, z: float, theta: float) -> np.ndarray:
    """
    Rota el vector (x, y, z) alrededor del eje Y por un ángulo theta en GRADOS.

    Parameters:
        x (float): Componente X del vector.
        y (float): Componente Y del vector.
        z (float): Componente Z del vector.
        theta (float): Ángulo de rotación en GRADOS.

    Returns:
        numpy.ndarray: Vector rotado con forma [x', y', z'].
    """
    theta = np.deg2rad(theta)  # convertir grados a radianes
    p = np.array([x, y, z], dtype=float)
    c, s = np.cos(theta), np.sin(theta)
    R = np.array([[ c, 0.0,  s],
                  [0.0, 1.0, 0.0],
                  [-s, 0.0,  c]], dtype=float)
    return R @ p


def rot_z(x: float, y: float, z: float, theta: float) -> np.ndarray:
    """
    Rota el vector (x, y, z) alrededor del eje Z por un ángulo theta en GRADOS.

    Parameters:
        x (float): Componente X del vector.
        y (float): Componente Y del vector.
        z (float): Componente Z del vector.
        theta (float): Ángulo de rotación en GRADOS.

    Returns:
        numpy.ndarray: Vector rotado con forma [x', y', z'].
    """
    theta = np.deg2rad(theta)  # convertir grados a radianes
    p = np.array([x, y, z], dtype=float)
    c, s = np.cos(theta), np.sin(theta)
    R = np.array([[ c, -s, 0.0],
                  [ s,  c, 0.0],
                  [0.0, 0.0, 1.0]], dtype=float)
    return R @ p


def rotar(x: float, y: float, z: float, theta: float, axis: str) -> np.ndarray:
    """
    Rota el vector (x, y, z) por un ángulo theta en GRADOS alrededor del eje indicado.

    Parameters:
        x (float): Componente X del vector.
        y (float): Componente Y del vector.
        z (float): Componente Z del vector.
        theta (float): Ángulo de rotación en GRADOS.
        axis (str): Eje de rotación. Puede ser 'x', 'y' o 'z' (minúscula o mayúscula).

    Returns:
        numpy.ndarray: Vector rotado con forma [x', y', z'].

    Raises:
        ValueError: Si el parámetro axis no es 'x', 'y' ni 'z'.
    """
    axis = axis.lower()
    if axis == 'x':
        return rot_x(x, y, z, theta)
    elif axis == 'y':
        return rot_y(x, y, z, theta)
    elif axis == 'z':
        return rot_z(x, y, z, theta)
    else:
        raise ValueError("axis debe ser 'x', 'y' o 'z'")


if __name__ == "__main__":
    # Ángulo de 90 grados
    ang = 90  

    print("Rotación en Z de (1,0,0):", rot_z(1, 0, 0, ang))  # esperado [0, 1, 0]
    print("Rotación en X de (0,1,0):", rot_x(0, 1, 0, ang))  # esperado [0, 0, 1]
    print("Rotación en Y de (0,0,1):", rot_y(0, 0, 1, ang))  # esperado [1, 0, 0]

    # Probando el wrapper
    print("Wrapper rotar en Z:", rotar(1, 0, 0, ang, 'z'))   # esperado [0, 1, 0]
