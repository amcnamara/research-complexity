import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Ring

/- Arrays extend the finite chunks arbitrarily. The argument in the note
   checks that the inspected coordinates stay inside the actual windows. -/
namespace SharedStrides
abbrev Bit := ZMod 2
abbrev Array2 := ℕ → ℕ → Bit
abbrev Source := ℕ × (ℕ → Bit)

def data : List Source → Array2
  | [], _, _ => 0
  | (h, y) :: t, j, a => y (a + j*h) + data t j a

def shift (h : ℕ) (f : Array2) : Array2 :=
  fun j a => f (j+1) a + f j (a+h)

def update (h : ℕ) (s : Source) : Source :=
  (s.1, fun v => s.2 (v+s.1) + s.2 (v+h))

def test : List ℕ → Array2 → Array2
  | [], f => f
  | h :: t, f => test t (shift h f)

theorem duplicate (x : Bit) : x + x = 0 := by
  have h : (2 : Bit) = 0 := by decide
  rw [← two_mul, h, zero_mul]

theorem updated (h : ℕ) (t : List Source) :
    shift h (data t) = data (t.map (update h)) := by
  induction t with
  | nil => funext j a; simp [shift, data]
  | cons s t ih =>
    rcases s with ⟨b, y⟩
    funext j a
    have e := congrFun (congrFun ih j) a
    simp only [List.map_cons, shift, update, data] at e ⊢
    rw [show a + (j+1)*b = a+j*b+b by ring,
        show a+h+j*b = a+j*b+h by ring, ← e]
    ring

theorem cancel (n : ℕ) (t : List Source) (len : t.length = n) :
    test (t.map Prod.fst) (data t) = fun _ _ => 0 := by
  induction n generalizing t with
  | zero => simp only [List.length_eq_zero_iff] at len; subst t; rfl
  | succ n ih =>
    cases t with
    | nil => simp at len
    | cons s t =>
      have step : t.length = n := by simpa using len
      rcases s with ⟨h, y⟩
      have e : shift h (data ((h, y) :: t)) = data (t.map (update h)) := by
        rw [← updated]
        funext j a
        simp only [data, shift]
        rw [show a + (j+1)*h = a+h+j*h by ring, add_add_add_comm, duplicate, zero_add]
      simp only [List.map_cons, test, e]
      have eq : (t.map (update h)).map Prod.fst = t.map Prod.fst := by
        rw [List.map_map]; rfl
      rw [← eq]
      exact ih _ (by simpa using step)

theorem pivot (hs : List ℕ) (f g : Array2) (j a : ℕ)
    (same : ∀ i x, i < j+hs.length → f i x = g i x) :
    test hs f j a + test hs g j a =
      f (j+hs.length) a + g (j+hs.length) a := by
  induction hs generalizing f g with
  | nil => rfl
  | cons h t ih =>
    simp only [List.length_cons] at same ⊢
    have lower : ∀ i x, i < j+t.length → shift h f i x = shift h g i x := by
      intro i x hi
      unfold shift
      rw [same (i+1) x (by omega), same i (x+h) (by omega)]
    change test t (shift h f) j a + test t (shift h g) j a = _
    rw [ih _ _ lower]
    simp only [shift]
    rw [same (j+t.length) (a+h) (by omega), add_add_add_comm, duplicate, add_zero]
    rfl

#print axioms updated
#print axioms cancel
#print axioms duplicate
#print axioms pivot
end SharedStrides
