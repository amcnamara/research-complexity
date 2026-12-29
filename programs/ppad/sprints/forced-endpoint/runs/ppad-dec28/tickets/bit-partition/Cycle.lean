import Std

/- The paper parameter is n+1 here, so the cyclic block is nonempty. -/
namespace BitPartition
abbrev Word (n : Nat) := Fin (n + 1) → Bool
variable {n : Nat}

def low : Word n := fun _ => false
def high : Word n := fun _ => true

def prev : Fin (n+1) → Fin (n+1) := Fin.cases (Fin.last n) Fin.castSucc

theorem cycle (t g : Word n) (h : ∀ i, t i = (g i && t (prev i))) :
    t = low ∨ (t = high ∧ ∀ i, g i = true) := by
  cases hz : t 0 with
  | false =>
    left
    funext i
    change t i = false
    induction i using Fin.induction with
    | zero => exact hz
    | succ j ih => simpa [prev, ih] using h j.succ
  | true =>
    have pull (i) (ht : t i = true) : g i = true ∧ t (prev i) = true :=
      Bool.and_eq_true_iff.mp ((h i).symm.trans ht)
    have all (i) : t i = true := by
      induction i using Fin.reverseInduction with
      | last => exact (pull 0 hz).2
      | cast j ih => exact (pull j.succ ih).2
    exact .inr ⟨funext all, fun i => (pull i (all i)).1⟩

structure V (n : Nat) where
  c : Bool
  t : Word n
  w : Word n
  f : Word n

def S (x : Word n) (a : V n) : V n :=
  ⟨a.t 0, high, fun i => a.t (prev i), fun i => !x i && a.t (prev i)⟩

def P (y : Word n) (a : V n) : V n :=
  ⟨false, fun i => if y i then a.f i else a.w i, low, low⟩

def s : V n := ⟨false, low, low, low⟩
def u : V n := ⟨false, high, low, low⟩
def v (x : Word n) : V n := S x u

def Clear (x y : Word n) : Prop := ∀ i, (!(x i && y i)) = true

theorem source (x y : Word n) :
    P y s = s ∧ S x s = u ∧ (u : V n) ≠ s ∧ P y u = s := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · simp [P, s, low]
    rfl
  · simp [S, s, low, u]
    rfl
  · intro h
    exact Bool.noConfusion (congrArg (fun a : V n => a.t 0) h)
  · simp [P, u, low, s]
    rfl

theorem localEq (x y : Word n) (a : V n) (i) :
    (P y (S x a)).t i = (!(x i && y i) && a.t (prev i)) := by
  simp only [P, S]
  cases x i <;> cases y i <;> rfl

theorem tails (x y : Word n) (a : V n) :
    P y (S x a) = a ↔ a = s ∨ (a = u ∧ Clear x y) := by
  constructor
  · intro h
    have ht (i) := (congrArg (fun b : V n => b.t i) h.symm).trans (localEq x y a i)
    have hshape : a = ⟨false, a.t, low, low⟩ := by
      conv => lhs; rw [← h]
      rw [show a.t = (P y (S x a)).t from congrArg V.t h.symm]
      rfl
    rcases cycle a.t (fun i => !(x i && y i)) ht with h0 | ⟨h1, hg⟩
    · left
      exact hshape.trans (by rw [h0]; rfl)
    · right
      exact ⟨hshape.trans (by rw [h1]; rfl), hg⟩
  · rintro (rfl | ⟨rfl, hc⟩)
    · rw [(source x y).2.1, (source x y).2.2.2]
    · have h : (P y (S x u)).t = high := by
        funext i
        rw [localEq, hc i]
        rfl
      exact congrArg (fun t => V.mk false t low low) h

theorem heads (x y : Word n) (a : V n) :
    S x (P y a) = a ↔ a = u ∨ (a = v x ∧ Clear x y) := by
  constructor
  · intro h
    have hp := (tails x y (P y a)).mp (congrArg (P y) h)
    rcases hp with e | ⟨e, hc⟩
    · exact .inl (h.symm.trans (by rw [e, (source x y).2.1]))
    · exact .inr ⟨h.symm.trans (congrArg (S x) e), hc⟩
  · rintro (rfl | ⟨rfl, hc⟩)
    · rw [(source x y).2.2.2, (source x y).2.1]
    · exact congrArg (S x) ((tails x y u).mpr (.inr ⟨rfl, hc⟩))

def Other (x y : Word n) (a : V n) : Prop :=
  a ≠ s ∧ ¬ (P y (S x a) = a ↔ S x (P y a) = a)

theorem others (x y : Word n) (a : V n) :
    Other x y a ↔ (Clear x y ∧ a = v x) ∨ (¬ Clear x y ∧ a = u) := by
  have hus := (source x y).2.2.1
  have hvs : v x ≠ s := fun e => Bool.noConfusion (congrArg V.c e)
  have hvu : v x ≠ u := fun e => Bool.noConfusion (congrArg V.c e)
  unfold Other
  rw [tails, heads]
  by_cases e : a = s
  · subst a
    simp [Ne.symm hus, Ne.symm hvs]
  by_cases f : a = u
  · subst a
    simp [hus, Ne.symm hvu]
  simp [e, f, and_comm]

def flip (x : Word n) : Word n := fun i => !x i

theorem diagonal (x : Word n) : Clear x (flip x) := by
  intro i
  simp [flip]

theorem cross (x z : Word n) (h : Clear x (flip z)) (k : Clear z (flip x)) : x = z := by
  funext i
  have a := h i
  have b := k i
  simp only [flip] at a b
  cases hx : x i <;> cases hz : z i <;> simp [hx, hz] at a b ⊢

-- A leaf for each complementary pair and one more for an intersecting pair.
def name {L : Type} (T : Word n → Word n → L) : Option (Word n) → L
  | none => T high high
  | some x => T x (flip x)

theorem distinct {L : Type} (T : Word n → Word n → L) (red : L → Prop)
    (correct : ∀ x y, red (T x y) ↔ Clear x y)
    (rect : ∀ x y a b, T x y = T a b → T x y = T x b)
    (p q : Option (Word n)) (h : name T p = name T q) : p = q := by
  have bad : ¬ red (T high high) := by
    intro r
    exact Bool.noConfusion (((correct _ _).mp r) 0)
  have yes (x : Word n) : red (T x (flip x)) := (correct _ _).mpr (diagonal x)
  cases p <;> cases q <;> simp only [name] at h
  · rfl
  · exact (bad (h.symm ▸ yes _)).elim
  · exact (bad (h ▸ yes _)).elim
  · rename_i x z
    have a := rect _ _ _ _ h
    have b := rect _ _ _ _ h.symm
    exact congrArg some (cross x z ((correct _ _).mp (a ▸ yes x))
      ((correct _ _).mp (b ▸ yes z)))

#print axioms distinct
#print axioms cycle
#print axioms source
#print axioms tails
#print axioms heads
#print axioms others
end BitPartition
