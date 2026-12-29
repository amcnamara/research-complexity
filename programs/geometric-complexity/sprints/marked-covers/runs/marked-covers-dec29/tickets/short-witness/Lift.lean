import Twist

/-!
The selected pair and the auxiliary blocks can have nontrivial products.
Use ordinary positive and negative double block exchanges. A commutator
restores every auxiliary block, including those hit by both words.
-/
namespace ShortWitness

open FramedPeriod FramedPeriod.Laws
local infixl:70 " ⋆ " => Laws.mul
attribute [local simp] assoc idLeft idRight invLeft invRight unmul mulInv
  inverseId inverseProd twice

variable {G I : Type} [Laws G]

def tot : List G → G
  | [] => e
  | x :: xs => x ⋆ tot xs

def turn (A : List G) (b : G) := A.map fun a => inv b ⋆ a ⋆ b

@[simp] theorem neutral (A : List G) : turn A e = A := by
  simp [turn]

theorem turns (A : List G) (a b : G) :
    turn (turn A a) b = turn A (a ⋆ b) := by
  simp [turn, Function.comp_def]

theorem rotated (A : List G) (b : G) :
    tot (turn A b) = inv b ⋆ tot A ⋆ b := by
  induction A with
  | nil => simp [turn, tot]
  | cons x xs ih =>
    change inv b ⋆ x ⋆ b ⋆ tot (turn xs b) = inv b ⋆ (x ⋆ tot xs) ⋆ b
    rw [ih]
    simp

def sign (a : G) (d : Bool) := if d then a else inv a

theorem fixed (A : List G) (b : G) (d : Bool) (h : tot A ⋆ b = b ⋆ tot A) :
    tot (turn A (sign b d)) = tot A := by
  rw [rotated]
  cases d with
  | true =>
    change inv b ⋆ tot A ⋆ b = _
    rw [assoc, h, unmul]
  | false =>
    change inv (inv b) ⋆ tot A ⋆ inv b = _
    rw [twice, ← h, assoc, invRight, idRight]

def loop (A B : List G) (d : Bool) : List G × List G :=
  if d then
    let C := turn A (tot B)
    (C, turn B (tot C))
  else
    let C := turn B (inv (tot A))
    (turn A (inv (tot C)), C)

theorem loop_effect (A B : List G) (d : Bool) (h : tot A ⋆ tot B = tot B ⋆ tot A) :
    loop A B d = (turn A (sign (tot B) d), turn B (sign (tot A) d)) := by
  cases d with
  | true =>
    have g : tot (turn A (tot B)) = tot A := fixed A _ true h
    simp [loop, sign, g]
  | false =>
    have g : tot (turn B (inv (tot A))) = tot B := fixed B _ false h.symm
    simp [loop, sign, g]

abbrev Word (I : Type) := List (I × Bool)

def value (s : I → G) : Word I → G
  | [] => e
  | (i,d) :: w => sign (s i) d ⋆ value s w

def back : Word I → Word I
  | [] => []
  | (i,d) :: w => back w ++ [(i,!d)]

def bracket (u v : Word I) := u ++ v ++ back u ++ back v

@[simp] theorem append_val (s : I → G) (u v : Word I) :
    value s (u ++ v) = value s u ⋆ value s v := by
  induction u with
  | nil => simp [value]
  | cons x u ih => cases x; simp [value, ih]

@[simp] theorem back_val (s : I → G) (u : Word I) :
    value s (back u) = inv (value s u) := by
  induction u with
  | nil => simp [back, value]
  | cons x u ih =>
    obtain ⟨i,d⟩ := x
    cases d <;> simp [back, value, ih, sign]

theorem inv_comm {a b : G} (h : a ⋆ b = b ⋆ a) : inv a ⋆ b = b ⋆ inv a := by
  calc
    _ = inv a ⋆ (b ⋆ a) ⋆ inv a := by simp
    _ = _ := by rw [← h, unmul]

theorem commutes (s : I → G) (b : G) (h : ∀ i, s i ⋆ b = b ⋆ s i) (w : Word I) :
    value s w ⋆ b = b ⋆ value s w := by
  induction w with
  | nil => simp [value]
  | cons l w ih =>
    obtain ⟨i,d⟩ := l
    have hd : sign (s i) d ⋆ b = b ⋆ sign (s i) d := by
      cases d
      · exact inv_comm (h i)
      · exact h i
    rw [value, assoc, ih, ← assoc, hd, assoc]

variable [DecidableEq I]

def atIndex (a : G) (j i : I) := if j = i then a else e

theorem clean (a : G) (j : I) (u v : Word I) :
    value (atIndex a j) (bracket u v) = e := by
  let s := atIndex a j
  have same : ∀ i l, s i ⋆ s l = s l ⋆ s i := by
    intro i l
    unfold s atIndex
    split <;> split <;> simp
  have swap : value s u ⋆ value s v = value s v ⋆ value s u :=
    commutes s _ (fun i => (commutes s (s i) (fun l => same l i) v).symm) u
  change value s (u ++ v ++ back u ++ back v) = _
  rw [append_val, append_val, append_val, back_val, back_val, swap]
  simp

structure Layout (G I : Type) where
  head : List G
  aux : I → List G

def step (S : Layout G I) (i : I) (d : Bool) : Layout G I :=
  let pair := loop S.head (S.aux i) d
  ⟨pair.1, fun j => if j = i then pair.2 else S.aux j⟩

def run (S : Layout G I) : Word I → Layout G I
  | [] => S
  | (i,d) :: w => run (step S i d) w

theorem track (S : Layout G I) (a : G) (s : I → G)
    (h : ∀ i, a ⋆ s i = s i ⋆ a) (ha : tot S.head = a)
    (hs : ∀ i, tot (S.aux i) = s i) (w : Word I) :
    (run S w).head = turn S.head (value s w) ∧
    ∀ j, (run S w).aux j = turn (S.aux j) (value (atIndex a j) w) := by
  induction w generalizing S with
  | nil => simp [run, value]
  | cons l w ih =>
    obtain ⟨i,d⟩ := l
    have eq : tot S.head ⋆ tot (S.aux i) = tot (S.aux i) ⋆ tot S.head := by
      rw [ha, hs, h]
    have head : (step S i d).head = turn S.head (sign (s i) d) := by
      simp only [step, loop_effect _ _ _ eq, hs]
    have aux (j : I) : (step S i d).aux j = turn (S.aux j) (sign (atIndex a j i) d) := by
      by_cases hj : j = i
      · subst j
        simp [step, loop_effect _ _ _ eq, atIndex, ha]
      · cases d <;> simp [step, atIndex, hj, sign]
    have ph : tot (step S i d).head = a := by
      rw [head, fixed _ _ _ (by rw [ha, h]), ha]
    have ps (j : I) : tot ((step S i d).aux j) = s j := by
      have comm : tot (S.aux j) ⋆ atIndex a j i = atIndex a j i ⋆ tot (S.aux j) := by
        rw [hs]
        unfold atIndex
        split
        · exact (h j).symm
        · simp
      rw [aux j, fixed _ _ _ comm, hs]
    obtain ⟨left, right⟩ := ih (step S i d) ph ps
    rw [run]
    constructor
    · rw [left, head, turns, value]
    · intro j
      rw [right j, aux j, turns, value]

theorem restored (S : Layout G I) (u v : Word I)
    (h : ∀ i, tot S.head ⋆ tot (S.aux i) = tot (S.aux i) ⋆ tot S.head) :
    let s := fun i => tot (S.aux i)
    (run S (bracket u v)).head = turn S.head (value s (bracket u v)) ∧
    (run S (bracket u v)).aux = S.aux := by
  obtain ⟨left, right⟩ := track S _ _ h rfl (fun _ => rfl) (bracket u v)
  refine ⟨left, ?_⟩
  funext j
  rw [right, clean, neutral]

#print axioms loop_effect
#print axioms track
#print axioms restored

end ShortWitness
