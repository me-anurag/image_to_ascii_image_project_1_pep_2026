def create_ascii_image():
    height = 43
    width = 60

    for row in range(height):
        for column in range(width):
            char = ' '

            if row == 0:
                pass
            if row == 1:
                if 33 <= column <= 34:
                    char = '.'

            if row == 2:
                if column == 25:
                    char = '.'
                elif column == 26:
                    char = '-'
                elif 27 <= column <= 28:
                    char = '='
                elif column == 29:
                    char = '+'
                elif column == 30:
                    char = '='
                elif column == 31:
                    char = '+'
                elif 32 <= column <= 38:
                    char = '*'
                elif column == 39:
                    char = '+'

            if row == 3:
                if column == 24:
                    char = '+'
                elif 25 <= column <= 28:
                    char = '*'
                elif 29 <= column <= 32:
                    char = '#'
                elif 33 <= column <= 40:
                    char = '*'
                elif column == 41:
                    char = '-'

            if row == 4:
                if column == 22:
                    char = '-'
                elif 23 <= column <= 27:
                    char = '*'
                elif 28 <= column <= 33:
                    char = '#'
                elif 34 <= column <= 40:
                    char = '*'
                elif column == 41:
                    char = '#'
                elif column == 42:
                    char = '*'

            if row == 5:
                if 22 <= column <= 24:
                    char = '*'
                elif column == 25:
                    char = '#'
                elif column == 26:
                    char = '*'
                elif 27 <= column <= 33:
                    char = '#'
                elif column == 34:
                    char = '*'
                elif column == 35:
                    char = '#'
                elif 36 <= column <= 38:
                    char = '*'
                elif 39 <= column <= 40:
                    char = '#'
                elif 41 <= column <= 43:
                    char = '*'
                elif column == 44:
                    char = '='

            if row == 6:
                if column == 21:
                    char = ':'
                elif 22 <= column <= 26:
                    char = '*'
                elif 27 <= column <= 28:
                    char = '#'
                elif column == 29:
                    char = '*'
                elif 30 <= column <= 35:
                    char = '#'
                elif column == 36:
                    char = '*'
                elif 37 <= column <= 39:
                    char = '#'
                elif 40 <= column <= 41:
                    char = '*'
                elif column == 42:
                    char = '#'
                elif 43 <= column <= 44:
                    char = '*'
                elif column == 45:
                    char = '+'

            if row == 7:
                if column == 21:
                    char = '+'
                elif column == 22:
                    char = '#'
                elif column == 23:
                    char = '*'
                elif column == 24:
                    char = '#'
                elif column == 25:
                    char = '*'
                elif 26 <= column <= 27:
                    char = '+'
                elif column == 28:
                    char = '*'
                elif column == 29:
                    char = '+'
                elif column == 30:
                    char = '*'
                elif 31 <= column <= 32:
                    char = '+'
                elif column == 33:
                    char = '='
                elif column == 34:
                    char = ':'
                elif column == 35:
                    char = '+'
                elif column == 36:
                    char = '*'
                elif column == 37:
                    char = '#'
                elif column == 38:
                    char = '*'
                elif 39 <= column <= 40:
                    char = '#'
                elif column == 41:
                    char = '*'
                elif 42 <= column <= 45:
                    char = '#'
                elif column == 46:
                    char = '='

            if row == 8:
                if column == 20:
                    char = '='
                elif 21 <= column <= 24:
                    char = '#'
                elif column == 25:
                    char = '*'
                elif column == 26:
                    char = '#'
                elif column == 27:
                    char = '*'
                elif column == 28:
                    char = '+'
                elif column == 29:
                    char = '='
                elif 30 <= column <= 31:
                    char = '-'
                elif column == 32:
                    char = ':'
                elif column == 33:
                    char = '-'
                elif 34 <= column <= 35:
                    char = ':'
                elif column == 36:
                    char = '.'
                elif column == 37:
                    char = ':'
                elif 38 <= column <= 41:
                    char = '-'
                elif column == 42:
                    char = '*'
                elif 43 <= column <= 45:
                    char = '#'
                elif column == 46:
                    char = '*'
                elif column == 47:
                    char = '-'

            if row == 9:
                if 20 <= column <= 24:
                    char = '#'
                elif column == 25:
                    char = '*'
                elif 26 <= column <= 28:
                    char = '+'
                elif 29 <= column <= 30:
                    char = '='
                elif column == 31:
                    char = '.'
                elif column == 36:
                    char = '-'
                elif column == 37:
                    char = '+'
                elif 38 <= column <= 40:
                    char = '='
                elif column == 41:
                    char = '-'
                elif column == 42:
                    char = '+'
                elif 43 <= column <= 46:
                    char = '#'
                elif column == 47:
                    char = '*'

            if row == 10:
                if column == 19:
                    char = '='
                elif 20 <= column <= 24:
                    char = '#'
                elif 25 <= column <= 26:
                    char = '-'
                elif 27 <= column <= 30:
                    char = '.'
                elif 31 <= column <= 32:
                    char = ':'
                elif 35 <= column <= 37:
                    char = ':'
                elif column == 38:
                    char = '*'
                elif column == 39:
                    char = '='
                elif column == 40:
                    char = '-'
                elif column == 41:
                    char = ':'
                elif column == 42:
                    char = '+'
                elif 43 <= column <= 47:
                    char = '#'
                elif column == 48:
                    char = '='

            if row == 11:
                if column == 19:
                    char = '='
                elif 20 <= column <= 24:
                    char = '#'
                elif column == 25:
                    char = '='
                elif 26 <= column <= 27:
                    char = ':'
                elif 28 <= column <= 30:
                    char = '-'
                elif 31 <= column <= 32:
                    char = '.'
                elif column == 33:
                    char = ':'
                elif column == 34:
                    char = '.'
                elif 35 <= column <= 36:
                    char = ':'
                elif 37 <= column <= 38:
                    char = '.'
                elif 39 <= column <= 40:
                    char = ':'
                elif column == 41:
                    char = '.'
                elif column == 42:
                    char = ':'
                elif column == 43:
                    char = '+'
                elif 44 <= column <= 46:
                    char = '#'
                elif column == 47:
                    char = '*'
                elif column == 48:
                    char = '='

            if row == 12:
                if column == 19:
                    char = ':'
                elif column == 20:
                    char = '#'
                elif column == 21:
                    char = '*'
                elif column == 22:
                    char = '#'
                elif column == 23:
                    char = '*'
                elif column == 24:
                    char = '#'
                elif column == 25:
                    char = '='
                elif column == 26:
                    char = ':'
                elif 27 <= column <= 29:
                    char = '.'
                elif column == 32:
                    char = '.'
                elif column == 33:
                    char = ':'
                elif 34 <= column <= 35:
                    char = '.'
                elif column == 36:
                    char = ':'
                elif 37 <= column <= 38:
                    char = '.'
                elif 40 <= column <= 41:
                    char = '.'
                elif column == 42:
                    char = ':'
                elif column == 43:
                    char = '='
                elif column == 44:
                    char = '*'
                elif 45 <= column <= 47:
                    char = '#'
                elif column == 48:
                    char = '='

            if row == 13:
                if 20 <= column <= 22:
                    char = '#'
                elif 23 <= column <= 24:
                    char = '*'
                elif column == 25:
                    char = '+'
                elif column == 26:
                    char = '-'
                elif column == 27:
                    char = ':'
                elif 28 <= column <= 30:
                    char = '.'
                elif column == 33:
                    char = ':'
                elif column == 34:
                    char = '.'
                elif column == 36:
                    char = ':'
                elif 39 <= column <= 41:
                    char = '.'
                elif column == 42:
                    char = ':'
                elif column == 43:
                    char = '='
                elif column == 44:
                    char = '*'
                elif column == 45:
                    char = '#'
                elif 46 <= column <= 47:
                    char = '*'
                elif column == 48:
                    char = '-'

            if row == 14:
                if column == 20:
                    char = ':'
                elif 21 <= column <= 23:
                    char = '#'
                elif column == 24:
                    char = '='
                elif column == 25:
                    char = '*'
                elif column == 26:
                    char = '='
                elif column == 27:
                    char = '-'
                elif column == 28:
                    char = ':'
                elif column == 29:
                    char = '.'
                elif 33 <= column <= 37:
                    char = ':'
                elif column == 40:
                    char = '.'
                elif column == 41:
                    char = ':'
                elif column == 42:
                    char = '-'
                elif column == 43:
                    char = '='
                elif column == 44:
                    char = '#'
                elif column == 45:
                    char = '*'
                elif column == 46:
                    char = '+'
                elif column == 47:
                    char = '.'

            if row == 15:
                if column == 21:
                    char = '.'
                elif 22 <= column <= 25:
                    char = '#'
                elif column == 26:
                    char = '='
                elif column == 27:
                    char = '-'
                elif column == 28:
                    char = ':'
                elif 29 <= column <= 31:
                    char = '.'
                elif column == 32:
                    char = ':'
                elif 33 <= column <= 34:
                    char = '.'
                elif column == 36:
                    char = '.'
                elif column == 37:
                    char = ':'
                elif 38 <= column <= 40:
                    char = '.'
                elif column == 41:
                    char = ':'
                elif column == 42:
                    char = '-'
                elif column == 43:
                    char = '='
                elif column == 44:
                    char = '#'
                elif column == 45:
                    char = '+'
                elif column == 46:
                    char = '.'

            if row == 16:
                if column == 22:
                    char = '-'
                elif 23 <= column <= 24:
                    char = '#'
                elif column == 25:
                    char = '*'
                elif 26 <= column <= 27:
                    char = '='
                elif column == 28:
                    char = '-'
                elif column == 29:
                    char = ':'
                elif 30 <= column <= 31:
                    char = '.'
                elif column == 32:
                    char = ':'
                elif column == 33:
                    char = '-'
                elif 34 <= column <= 37:
                    char = ':'
                elif 38 <= column <= 40:
                    char = '.'
                elif 41 <= column <= 42:
                    char = '-'
                elif column == 43:
                    char = '#'
                elif column == 44:
                    char = '*'
                elif column == 45:
                    char = '+'

            if row == 17:
                if column == 24:
                    char = '+'
                elif column == 25:
                    char = '*'
                elif column == 26:
                    char = '-'
                elif 27 <= column <= 28:
                    char = '='
                elif column == 29:
                    char = '-'
                elif 30 <= column <= 31:
                    char = ':'
                elif column == 32:
                    char = '.'
                elif 34 <= column <= 35:
                    char = '.'
                elif column == 38:
                    char = '.'
                elif column == 39:
                    char = ':'
                elif column == 40:
                    char = '-'
                elif column == 41:
                    char = '='
                elif column == 42:
                    char = '+'
                elif column == 43:
                    char = '*'
                elif column == 44:
                    char = '='

            if row == 18:
                if column == 23:
                    char = '-'
                elif 24 <= column <= 25:
                    char = ':'
                elif 26 <= column <= 28:
                    char = '-'
                elif 29 <= column <= 31:
                    char = '='
                elif 32 <= column <= 33:
                    char = ':'
                elif column == 34:
                    char = '.'
                elif 37 <= column <= 38:
                    char = ':'
                elif column == 39:
                    char = '='
                elif column == 40:
                    char = '+'
                elif column == 41:
                    char = '='
                elif column == 42:
                    char = '*'
                elif column == 43:
                    char = '.'

            if row == 19:
                if column == 22:
                    char = '+'
                elif 23 <= column <= 24:
                    char = '#'
                elif 25 <= column <= 26:
                    char = '='
                elif column == 27:
                    char = '-'
                elif 28 <= column <= 30:
                    char = ':'
                elif column == 31:
                    char = '-'
                elif 32 <= column <= 33:
                    char = '='
                elif 34 <= column <= 35:
                    char = '-'
                elif 36 <= column <= 37:
                    char = '='
                elif 38 <= column <= 39:
                    char = '+'
                elif column == 40:
                    char = '='
                elif 41 <= column <= 42:
                    char = '+'

            if row == 20:
                if column == 19:
                    char = '+'
                elif 20 <= column <= 25:
                    char = '#'
                elif column == 26:
                    char = '='
                elif column == 27:
                    char = '-'
                elif 28 <= column <= 29:
                    char = ':'
                elif 30 <= column <= 32:
                    char = '.'
                elif 33 <= column <= 37:
                    char = ':'
                elif 38 <= column <= 39:
                    char = '-'
                elif column == 40:
                    char = '='
                elif 41 <= column <= 42:
                    char = '*'

            if row == 21:
                if column == 14:
                    char = ':'
                elif 15 <= column <= 16:
                    char = '='
                elif column == 17:
                    char = '*'
                elif 18 <= column <= 25:
                    char = '#'
                elif column == 26:
                    char = '+'
                elif 29 <= column <= 32:
                    char = '.'
                elif 33 <= column <= 36:
                    char = ':'
                elif 37 <= column <= 39:
                    char = '-'
                elif column == 40:
                    char = '='
                elif column == 41:
                    char = '*'
                elif column == 42:
                    char = '#'
                elif column == 43:
                    char = '+'

            if row == 22:
                if column == 11:
                    char = '='
                elif 12 <= column <= 14:
                    char = '*'
                elif 15 <= column <= 20:
                    char = '#'
                elif 21 <= column <= 22:
                    char = '%'
                elif 23 <= column <= 26:
                    char = '#'
                elif column == 27:
                    char = '='
                elif column == 32:
                    char = '.'
                elif 33 <= column <= 38:
                    char = ':'
                elif column == 39:
                    char = '-'
                elif column == 40:
                    char = '+'
                elif column == 41:
                    char = '-'
                elif column == 42:
                    char = '+'
                elif 43 <= column <= 45:
                    char = '#'
                elif column == 46:
                    char = '*'

            if row == 23:
                if column == 7:
                    char = ':'
                elif column == 8:
                    char = '+'
                elif 9 <= column <= 17:
                    char = '#'
                elif 18 <= column <= 24:
                    char = '%'
                elif 25 <= column <= 28:
                    char = '#'
                elif column == 35:
                    char = '-'
                elif column == 36:
                    char = ':'
                elif column == 37:
                    char = '.'
                elif column == 38:
                    char = ':'
                elif column == 39:
                    char = '-'
                elif column == 40:
                    char = '+'
                elif column == 41:
                    char = '-'
                elif 43 <= column <= 48:
                    char = '#'
                elif column == 49:
                    char = '*'
                elif column == 50:
                    char = '-'

            if row == 24:
                if column == 5:
                    char = '='
                elif 6 <= column <= 11:
                    char = '#'
                elif 12 <= column <= 26:
                    char = '%'
                elif 27 <= column <= 29:
                    char = '#'
                elif column == 30:
                    char = '.'
                elif column == 43:
                    char = '='
                elif 44 <= column <= 52:
                    char = '#'
                elif column == 53:
                    char = '-'

            if row == 25:
                if 3 <= column <= 9:
                    char = '#'
                elif 10 <= column <= 12:
                    char = '%'
                elif 13 <= column <= 17:
                    char = '#'
                elif 18 <= column <= 28:
                    char = '%'
                elif 29 <= column <= 30:
                    char = '#'
                elif column == 31:
                    char = '.'
                elif column == 44:
                    char = '+'
                elif 45 <= column <= 54:
                    char = '#'
                elif column == 55:
                    char = '+'

            if row == 26:
                if column == 2:
                    char = '#'
                elif column == 3:
                    char = '%'
                elif column == 4:
                    char = '#'
                elif 5 <= column <= 9:
                    char = '%'
                elif 10 <= column <= 11:
                    char = '#'
                elif column == 12:
                    char = '%'
                elif 13 <= column <= 15:
                    char = '#'
                elif 16 <= column <= 30:
                    char = '%'
                elif column == 31:
                    char = '#'
                elif column == 45:
                    char = '+'
                elif 46 <= column <= 56:
                    char = '#'
                elif column == 57:
                    char = '*'

            if row == 27:
                if column == 1:
                    char = '*'
                elif column == 2:
                    char = '#'
                elif 3 <= column <= 7:
                    char = '%'
                elif column == 8:
                    char = '#'
                elif 9 <= column <= 11:
                    char = '%'
                elif 12 <= column <= 13:
                    char = '#'
                elif 14 <= column <= 32:
                    char = '%'
                elif column == 33:
                    char = '.'
                elif column == 46:
                    char = '+'
                elif column == 47:
                    char = '%'
                elif 48 <= column <= 58:
                    char = '#'
                elif column == 59:
                    char = '+'

            if row == 28:
                if column == 0:
                    char = '*'
                elif column == 1:
                    char = '#'
                elif 2 <= column <= 8:
                    char = '%'
                elif 9 <= column <= 12:
                    char = '#'
                elif column == 13:
                    char = '+'
                elif column == 14:
                    char = '#'
                elif 15 <= column <= 32:
                    char = '%'
                elif column == 33:
                    char = '#'
                elif column == 47:
                    char = '*'
                elif column == 48:
                    char = '#'
                elif 49 <= column <= 58:
                    char = '%'
                elif column == 59:
                    char = '#'

            if row == 29:
                if column == 0:
                    char = '#'
                elif 1 <= column <= 8:
                    char = '%'
                elif column == 9:
                    char = '#'
                elif 10 <= column <= 11:
                    char = '*'
                elif column == 12:
                    char = '='
                elif column == 13:
                    char = '*'
                elif 14 <= column <= 18:
                    char = '#'
                elif 19 <= column <= 34:
                    char = '%'
                elif column == 48:
                    char = '*'
                elif column == 49:
                    char = '#'
                elif 50 <= column <= 59:
                    char = '%'

            if row == 30:
                if 0 <= column <= 5:
                    char = '%'
                elif 6 <= column <= 7:
                    char = '#'
                elif 8 <= column <= 9:
                    char = '%'
                elif 10 <= column <= 11:
                    char = '*'
                elif column == 12:
                    char = '+'
                elif 13 <= column <= 14:
                    char = '#'
                elif column == 15:
                    char = '*'
                elif 16 <= column <= 17:
                    char = '='
                elif column == 18:
                    char = '+'
                elif column == 19:
                    char = '#'
                elif 20 <= column <= 34:
                    char = '%'
                elif column == 35:
                    char = '*'
                elif column == 49:
                    char = '#'
                elif 50 <= column <= 58:
                    char = '%'
                elif column == 59:
                    char = '#'

            if row == 31:
                if 0 <= column <= 7:
                    char = '%'
                elif 8 <= column <= 9:
                    char = '#'
                elif column == 10:
                    char = '%'
                elif 11 <= column <= 14:
                    char = '#'
                elif 15 <= column <= 18:
                    char = '='
                elif column == 19:
                    char = '*'
                elif column == 20:
                    char = '#'
                elif 21 <= column <= 35:
                    char = '%'
                elif column == 36:
                    char = ':'
                elif column == 49:
                    char = '-'
                elif 50 <= column <= 59:
                    char = '%'

            if row == 32:
                if 0 <= column <= 5:
                    char = '%'
                elif 6 <= column <= 11:
                    char = '#'
                elif 12 <= column <= 13:
                    char = '%'
                elif column == 14:
                    char = '+'
                elif column == 15:
                    char = '-'
                elif column == 16:
                    char = '='
                elif column == 17:
                    char = '-'
                elif column == 18:
                    char = '+'
                elif column == 19:
                    char = '*'
                elif 20 <= column <= 21:
                    char = '#'
                elif 22 <= column <= 24:
                    char = '%'
                elif 25 <= column <= 27:
                    char = '#'
                elif 28 <= column <= 33:
                    char = '%'
                elif column == 34:
                    char = '#'
                elif column == 35:
                    char = '%'
                elif column == 36:
                    char = '*'
                elif column == 50:
                    char = '#'
                elif 51 <= column <= 59:
                    char = '%'

            if row == 33:
                if 0 <= column <= 4:
                    char = '%'
                elif column == 5:
                    char = '#'
                elif 6 <= column <= 7:
                    char = '*'
                elif column == 8:
                    char = '#'
                elif column == 9:
                    char = '%'
                elif 10 <= column <= 11:
                    char = '#'
                elif column == 12:
                    char = '*'
                elif column == 13:
                    char = '#'
                elif column == 14:
                    char = '+'
                elif 15 <= column <= 16:
                    char = '='
                elif column == 17:
                    char = '-'
                elif column == 18:
                    char = '='
                elif column == 19:
                    char = '+'
                elif 20 <= column <= 21:
                    char = '*'
                elif column == 22:
                    char = '#'
                elif 23 <= column <= 24:
                    char = '%'
                elif 25 <= column <= 30:
                    char = '#'
                elif column == 31:
                    char = '*'
                elif 32 <= column <= 36:
                    char = '#'
                elif column == 50:
                    char = '='
                elif column == 51:
                    char = '%'
                elif column == 52:
                    char = '#'
                elif 53 <= column <= 59:
                    char = '%'

            if row == 34:
                if 0 <= column <= 4:
                    char = '%'
                elif 5 <= column <= 6:
                    char = '#'
                elif column == 7:
                    char = '*'
                elif column == 8:
                    char = '#'
                elif column == 9:
                    char = '%'
                elif column == 10:
                    char = '#'
                elif 11 <= column <= 13:
                    char = '*'
                elif 14 <= column <= 16:
                    char = '+'
                elif 17 <= column <= 18:
                    char = '='
                elif 19 <= column <= 20:
                    char = '+'
                elif 21 <= column <= 22:
                    char = '*'
                elif column == 23:
                    char = '#'
                elif 24 <= column <= 25:
                    char = '%'
                elif column == 26:
                    char = '#'
                elif column == 27:
                    char = '+'
                elif column == 28:
                    char = '-'
                elif 29 <= column <= 30:
                    char = '='
                elif column == 31:
                    char = '-'
                elif 32 <= column <= 33:
                    char = '='
                elif column == 34:
                    char = '*'
                elif column == 35:
                    char = '+'
                elif column == 36:
                    char = '*'
                elif column == 37:
                    char = '-'
                elif column == 50:
                    char = ':'
                elif 51 <= column <= 55:
                    char = '#'
                elif 56 <= column <= 59:
                    char = '%'

            if row == 35:
                if 0 <= column <= 2:
                    char = '%'
                elif 3 <= column <= 5:
                    char = '#'
                elif column == 6:
                    char = '*'
                elif column == 7:
                    char = '+'
                elif 8 <= column <= 13:
                    char = '*'
                elif column == 14:
                    char = '+'
                elif 15 <= column <= 16:
                    char = '*'
                elif column == 17:
                    char = '+'
                elif column == 18:
                    char = '-'
                elif column == 19:
                    char = '='
                elif 20 <= column <= 23:
                    char = '+'
                elif column == 24:
                    char = '*'
                elif column == 25:
                    char = '#'
                elif column == 26:
                    char = '%'
                elif column == 27:
                    char = '#'
                elif column == 28:
                    char = '+'
                elif column == 29:
                    char = '='
                elif column == 30:
                    char = '+'
                elif 31 <= column <= 33:
                    char = '*'
                elif column == 34:
                    char = '-'
                elif column == 35:
                    char = '+'
                elif 36 <= column <= 37:
                    char = '*'
                elif column == 50:
                    char = '-'
                elif 51 <= column <= 56:
                    char = '#'
                elif 57 <= column <= 59:
                    char = '%'

            if row == 36:
                if 0 <= column <= 1:
                    char = '%'
                elif 2 <= column <= 7:
                    char = '#'
                elif column == 8:
                    char = '*'
                elif column == 9:
                    char = '#'
                elif 10 <= column <= 11:
                    char = '*'
                elif column == 12:
                    char = '#'
                elif 13 <= column <= 14:
                    char = '*'
                elif 15 <= column <= 16:
                    char = '#'
                elif column == 17:
                    char = '*'
                elif 18 <= column <= 19:
                    char = '='
                elif 20 <= column <= 21:
                    char = '+'
                elif 22 <= column <= 23:
                    char = '='
                elif column == 24:
                    char = '+'
                elif column == 25:
                    char = '*'
                elif 26 <= column <= 27:
                    char = '#'
                elif column == 28:
                    char = '='
                elif column == 29:
                    char = '-'
                elif column == 30:
                    char = '='
                elif column == 31:
                    char = '*'
                elif column == 32:
                    char = '#'
                elif 33 <= column <= 34:
                    char = '%'
                elif column == 35:
                    char = '#'
                elif column == 36:
                    char = '*'
                elif column == 37:
                    char = '+'
                elif column == 50:
                    char = '+'
                elif 51 <= column <= 53:
                    char = '*'
                elif 54 <= column <= 55:
                    char = '#'
                elif 56 <= column <= 59:
                    char = '%'

            if row == 37:
                if 0 <= column <= 1:
                    char = '%'
                elif column == 2:
                    char = '#'
                elif column == 3:
                    char = '*'
                elif column == 4:
                    char = '+'
                elif column == 5:
                    char = '*'
                elif 6 <= column <= 7:
                    char = '#'
                elif 8 <= column <= 9:
                    char = '*'
                elif column == 10:
                    char = '#'
                elif 11 <= column <= 12:
                    char = '*'
                elif 13 <= column <= 16:
                    char = '#'
                elif column == 17:
                    char = '*'
                elif 18 <= column <= 19:
                    char = '='
                elif column == 20:
                    char = '+'
                elif column == 21:
                    char = '='
                elif column == 22:
                    char = '+'
                elif 23 <= column <= 25:
                    char = '*'
                elif column == 26:
                    char = '+'
                elif column == 27:
                    char = '#'
                elif column == 28:
                    char = '*'
                elif 29 <= column <= 30:
                    char = '+'
                elif column == 31:
                    char = '='
                elif column == 32:
                    char = '+'
                elif column == 33:
                    char = '*'
                elif column == 34:
                    char = '#'
                elif column == 35:
                    char = '+'
                elif column == 36:
                    char = '*'
                elif column == 37:
                    char = '+'
                elif column == 38:
                    char = ':'
                elif column == 50:
                    char = '#'
                elif 51 <= column <= 52:
                    char = '*'
                elif 53 <= column <= 54:
                    char = '#'
                elif 55 <= column <= 59:
                    char = '%'

            if row == 38:
                if 0 <= column <= 2:
                    char = '%'
                elif 3 <= column <= 4:
                    char = '*'
                elif column == 5:
                    char = '+'
                elif column == 6:
                    char = '*'
                elif 7 <= column <= 8:
                    char = '#'
                elif 9 <= column <= 11:
                    char = '*'
                elif column == 12:
                    char = '%'
                elif column == 13:
                    char = '#'
                elif 14 <= column <= 15:
                    char = '%'
                elif column == 16:
                    char = '#'
                elif column == 17:
                    char = '*'
                elif 18 <= column <= 19:
                    char = '='
                elif 20 <= column <= 22:
                    char = '+'
                elif column == 23:
                    char = '*'
                elif 24 <= column <= 25:
                    char = '#'
                elif 26 <= column <= 27:
                    char = '%'
                elif column == 28:
                    char = '#'
                elif 29 <= column <= 33:
                    char = '+'
                elif column == 34:
                    char = '='
                elif column == 35:
                    char = '#'
                elif column == 36:
                    char = '%'
                elif column == 37:
                    char = '#'
                elif column == 38:
                    char = '='
                elif column == 49:
                    char = '='
                elif column == 50:
                    char = '*'
                elif 51 <= column <= 54:
                    char = '#'
                elif 55 <= column <= 59:
                    char = '%'

            if row == 39:
                if 0 <= column <= 1:
                    char = '%'
                elif column == 2:
                    char = '#'
                elif column == 3:
                    char = '*'
                elif column == 4:
                    char = '+'
                elif column == 5:
                    char = '*'
                elif column == 6:
                    char = '+'
                elif 7 <= column <= 11:
                    char = '#'
                elif 12 <= column <= 16:
                    char = '%'
                elif column == 17:
                    char = '#'
                elif column == 18:
                    char = '*'
                elif column == 19:
                    char = '+'
                elif 20 <= column <= 22:
                    char = '*'
                elif column == 23:
                    char = '+'
                elif column == 24:
                    char = '='
                elif column == 25:
                    char = '#'
                elif 26 <= column <= 27:
                    char = '*'
                elif column == 28:
                    char = '%'
                elif column == 29:
                    char = '#'
                elif 30 <= column <= 31:
                    char = '+'
                elif column == 32:
                    char = '*'
                elif 33 <= column <= 34:
                    char = '+'
                elif column == 35:
                    char = '*'
                elif 36 <= column <= 37:
                    char = '#'
                elif column == 38:
                    char = '+'
                elif 49 <= column <= 50:
                    char = '*'
                elif 51 <= column <= 54:
                    char = '#'
                elif 55 <= column <= 59:
                    char = '%'

            if row == 40:
                if 0 <= column <= 2:
                    char = '%'
                elif column == 3:
                    char = '#'
                elif column == 4:
                    char = '+'
                elif column == 5:
                    char = '='
                elif column == 6:
                    char = '+'
                elif column == 7:
                    char = '*'
                elif 8 <= column <= 9:
                    char = '%'
                elif column == 10:
                    char = '#'
                elif 11 <= column <= 17:
                    char = '%'
                elif 18 <= column <= 19:
                    char = '#'
                elif 20 <= column <= 21:
                    char = '*'
                elif column == 22:
                    char = '+'
                elif column == 23:
                    char = '#'
                elif column == 24:
                    char = '%'
                elif 25 <= column <= 29:
                    char = '#'
                elif column == 30:
                    char = '%'
                elif column == 31:
                    char = '#'
                elif 32 <= column <= 33:
                    char = '*'
                elif column == 34:
                    char = '#'
                elif column == 35:
                    char = '%'
                elif 36 <= column <= 38:
                    char = '#'
                elif column == 48:
                    char = '-'
                elif 49 <= column <= 50:
                    char = '#'
                elif 51 <= column <= 53:
                    char = '*'
                elif column == 54:
                    char = '#'
                elif 55 <= column <= 59:
                    char = '%'

            if row == 41:
                if 0 <= column <= 1:
                    char = '#'
                elif column == 2:
                    char = '*'
                elif 3 <= column <= 4:
                    char = '#'
                elif 5 <= column <= 7:
                    char = '+'
                elif column == 8:
                    char = '*'
                elif 9 <= column <= 10:
                    char = '#'
                elif 11 <= column <= 17:
                    char = '%'
                elif 18 <= column <= 19:
                    char = '#'
                elif column == 20:
                    char = '*'
                elif column == 21:
                    char = '#'
                elif 22 <= column <= 23:
                    char = '%'
                elif 24 <= column <= 28:
                    char = '#'
                elif 29 <= column <= 33:
                    char = '%'
                elif 34 <= column <= 35:
                    char = '#'
                elif 36 <= column <= 38:
                    char = '%'
                elif column == 39:
                    char = '.'
                elif 48 <= column <= 50:
                    char = '*'
                elif column == 51:
                    char = '+'
                elif 52 <= column <= 53:
                    char = '*'
                elif column == 54:
                    char = '#'
                elif 55 <= column <= 59:
                    char = '%'

            if row == 42:
                if column == 0:
                    char = '#'
                elif column == 1:
                    char = '*'
                elif column == 2:
                    char = '+'
                elif column == 3:
                    char = '*'
                elif column == 4:
                    char = '+'
                elif 5 <= column <= 6:
                    char = '='
                elif column == 7:
                    char = '+'
                elif 8 <= column <= 9:
                    char = '*'
                elif 10 <= column <= 17:
                    char = '%'
                elif 18 <= column <= 19:
                    char = '#'
                elif 20 <= column <= 22:
                    char = '%'
                elif column == 23:
                    char = '#'
                elif column == 24:
                    char = '*'
                elif 25 <= column <= 27:
                    char = '#'
                elif 28 <= column <= 38:
                    char = '%'
                elif column == 39:
                    char = '-'
                elif column == 47:
                    char = '+'
                elif column == 48:
                    char = '#'
                elif 49 <= column <= 50:
                    char = '*'
                elif 51 <= column <= 52:
                    char = '#'
                elif 53 <= column <= 59:
                    char = '%'

            print(char, end='')
        print()

create_ascii_image()
