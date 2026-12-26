import Std

/-!
An affine threshold of shallow decision trees misses parity on the full cube.
Integer scores include the bias as a constant leaf and the coefficients in the
leaf values. Use twice the margin plus one for an integral threshold with ties
accepted. The number of trees and the size of their labels are unrestricted.
-/
namespace GuardPrior

abbrev Word (n : Nat) := Fin n → Bool
variable {n : Nat}

def cons (b : Bool) (x : Word n) : Word (n+1) := Fin.cases b x

def parity : {n : Nat} → Word n → Bool
  | 0, _ => false
  | _+1, x => if x 0 then !(parity fun j => x j.succ) else parity fun j => x j.succ

def alt : {n : Nat} → (Word n → Int) → Int
  | 0, f => f Fin.elim0
  | _+1, f => alt (fun x => f (cons false x)) - alt (fun x => f (cons true x))

theorem alt_add (f g : Word n → Int) :
    alt (fun x => f x + g x) = alt f + alt g := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [alt, ih]
    omega

theorem alt_zero (n : Nat) : alt (fun _ : Word n => 0) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => simp [alt, ih]

theorem unused (i : Fin n) (f : Word n → Int)
    (hi : ∀ x y : Word n, (∀ j, j ≠ i → x j = y j) → f x = f y) :
    alt f = 0 := by
  induction n with
  | zero => exact Fin.elim0 i
  | succ n ih =>
    rw [alt]
    cases i using Fin.cases with
    | zero =>
      have eq : (fun x => f (cons false x)) = (fun x => f (cons true x)) := by
        funext x
        apply hi
        intro j hj
        cases j using Fin.cases with
        | zero => contradiction
        | succ j => simp [cons]
      rw [eq, Int.sub_self]
    | succ i =>
      have part (b : Bool) : alt (fun x => f (cons b x)) = 0 := by
        apply ih i
        intro x y h
        apply hi
        intro j hj
        cases j using Fin.cases with
        | zero => simp [cons]
        | succ j =>
          simp only [cons, Fin.cases_succ]
          exact h j (fun e => hj (congrArg Fin.succ e))
      rw [part, part, Int.sub_self]

theorem cover (l : List Nat) (k : Nat) (h : ∀ i, i < k → i ∈ l) : k ≤ l.length := by
  induction k generalizing l with
  | zero => omega
  | succ k ih =>
    have top := h k (by omega)
    have lower := ih (l.erase k) (by
      intro i hi
      rw [List.mem_erase_of_ne (by omega : i ≠ k)]
      exact h i (by omega))
    rw [List.length_erase_of_mem top] at lower
    cases l with
    | nil => simp at top
    | cons a l => simp only [List.length_cons] at *; omega

inductive Tree (n : Nat) where
  | leaf (v : Int)
  | ask (i : Fin n) (left right : Tree n)

def Tree.eval : Tree n → Word n → Int
  | .leaf v, _ => v
  | .ask i l r, x => if x i then r.eval x else l.eval x

def Tree.depth : Tree n → Nat
  | .leaf _ => 0
  | .ask _ l r => 1 + max l.depth r.depth

/-- The mask fixes the outcomes of the queries above this node. -/
theorem path (t : Tree n) (l : List Nat) (mask : Word n → Bool)
    (short : l.length + t.depth < n)
    (dep : ∀ x y : Word n, (∀ j : Fin n, j.val ∈ l → x j = y j) → mask x = mask y) :
    alt (fun x => if mask x then t.eval x else 0) = 0 := by
  induction t generalizing l mask with
  | leaf v =>
    have gap : ∃ i, i < n ∧ i ∉ l := by
      apply Classical.byContradiction
      intro h
      have c := cover l n (fun i lt => by
        apply Classical.byContradiction
        intro hn
        exact h ⟨i, lt, hn⟩)
      omega
    obtain ⟨a, ha, miss⟩ := gap
    apply unused ⟨a, ha⟩
    intro x y h
    have e := dep x y (fun j inL => h j (fun eq => miss (by rw [eq] at inL; exact inL)))
    simp [Tree.eval, e]
  | ask i s t left right =>
    have aux (b : Bool) (x y : Word n)
        (h : ∀ j : Fin n, j.val ∈ i.val :: l → x j = y j) :
        (mask x && (x i == b)) = (mask y && (y i == b)) := by
      rw [dep x y (fun j hj => h j (by simp [hj])), h i (by simp)]
    simp only [Tree.depth] at short
    have hl := left (i.val :: l) (fun x => mask x && (x i == false))
      (by simp only [List.length_cons]; omega) (aux false)
    have hr := right (i.val :: l) (fun x => mask x && (x i == true))
      (by simp only [List.length_cons]; omega) (aux true)
    have split : (fun x => if mask x then (Tree.ask i s t).eval x else 0) =
        fun x => (if mask x && (x i == false) then s.eval x else 0) +
                 (if mask x && (x i == true) then t.eval x else 0) := by
      funext x
      cases em : mask x <;> cases ei : x i <;> simp [Tree.eval, em, ei]
    rw [split, alt_add, hl, hr, Int.add_zero]

def score (ts : List (Tree n)) (x : Word n) : Int := (ts.map (fun t => t.eval x)).sum

theorem cancel (ts : List (Tree n)) (h : ∀ t ∈ ts, t.depth < n) :
    alt (score ts) = 0 := by
  induction ts with
  | nil => simpa [score] using alt_zero n
  | cons t ts ih =>
    have hc := path t [] (fun _ => true) (by simpa using h t (by simp))
      (by intros; rfl)
    simp only [↓reduceIte] at hc
    change alt (fun x => t.eval x + score ts x) = 0
    rw [alt_add, hc, ih (fun v hv => h v (by simp [hv])), Int.add_zero]

theorem signed (f : Word n → Int) (b : Bool)
    (sep : ∀ x, if parity x = b then 0 < f x else f x < 0) :
    if b then alt f < 0 else 0 < alt f := by
  induction n generalizing b with
  | zero =>
    specialize sep Fin.elim0
    cases b <;> simpa [parity, alt] using sep
  | succ n ih =>
    have lo := ih (fun x => f (cons false x)) b (fun x => by
      simpa [parity, cons] using sep (cons false x))
    have hi := ih (fun x => f (cons true x)) (!b) (fun x => by
      have ss := sep (cons true x)
      cases b <;> cases ex : parity x <;> simp [parity, cons, ex] at ss ⊢ <;> exact ss)
    rw [alt]
    cases b <;> simp only [Bool.not_false, Bool.not_true, Bool.false_eq_true, ↓reduceIte] at * <;> omega

theorem parity_barrier (ts : List (Tree n)) (h : ∀ t ∈ ts, t.depth < n) (b : Bool) :
    ¬ (∀ x, if parity x = b then 0 < score ts x else score ts x < 0) := by
  intro sep
  have bad := signed (score ts) b sep
  rw [cancel ts h] at bad
  cases b <;> simp at bad

#print axioms cancel
#print axioms signed
#print axioms parity_barrier
end GuardPrior
