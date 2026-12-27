import Std

namespace SixLift
abbrev I := Fin 4
abbrev Word := I → Bool
def wt (w : Word) := (w 0).toNat + (w 1).toNat + (w 2).toNat + (w 3).toNat
def L (w : Word) := (w 0 || w 1) || (w 2 || w 3)
def K (w : Word) :=
  ((w 0 && w 1) && (w 2 || w 3)) || ((w 0 || w 1) && (w 2 && w 3))
def guard (g : Bool) (w : Word) := K w || (g && L w)
def cont (a d : Bool) (w : Word) (z : Bool) := a || K w || (d && L w && z)
def live (w : Word) := K w = false ∧ L w = true

theorem thresholds (w : Word) : (K w = true ↔ 3 ≤ wt w) ∧ (L w = true ↔ 1 ≤ wt w) := by
  unfold K L wt
  generalize w 0 = a; generalize w 1 = b; generalize w 2 = c; generalize w 3 = d
  cases a <;> cases b <;> cases c <;> cases d <;> decide

theorem layers (a d g : Bool) (w : Word) :
    ((cont a d w false = false ∧ cont a d w true = true) ↔
      a = false ∧ d = true ∧ live w) ∧
    cont a d w (!(guard g w)) = (a || K w || (L w && (a || (d && !g)))) := by
  unfold cont guard live
  generalize K w = k; generalize L w = l
  cases a <;> cases d <;> cases g <;> cases k <;> cases l <;> decide

def single (i : I) : Word := fun k => decide (k = i)
def double (i j : I) : Word := fun k => decide (k = i ∨ k = j)
def patch (w : Word) (i j : I) (a b : Bool) : Word :=
  fun k => if k = i then a else if k = j then b else w k
def sub (w t : Word) (i j : I) := patch w i j (!(t i)) (!(t j))
def le (w v : Word) := ∀ k, w k = true → v k = true

-- Constituent facts about the actual substituted words.
theorem singles : ∀ i j k : I, i ≠ j → i ≠ k → j ≠ k →
    live (single i) ∧
    guard false (patch (single i) j k true true) ≠ guard false (single i) := by
  unfold live
  decide

theorem doubles : ∀ i j : I, i ≠ j →
    live (double i j) ∧ le (single i) (double i j) ∧ le (single j) (double i j) ∧
    guard true (patch (double i j) i j false false) ≠ guard true (double i j) := by
  unfold live le
  decide

def Valid (g : Bool) (T : Word → Word) : Prop :=
  ∀ w, live w → ∀ i j, i ≠ j → guard g (sub w (T w) i j) = guard g w

def constant (b : Bool) : Word → Word := fun _ _ => b

theorem mass (x y : Word) (h : le x y) : wt x ≤ wt y := by
  have one : ∀ a b : Bool, (a = true → b = true) → a.toNat ≤ b.toNat := by decide
  unfold wt
  exact Nat.add_le_add (Nat.add_le_add (Nat.add_le_add
    (one _ _ (h 0)) (one _ _ (h 1))) (one _ _ (h 2))) (one _ _ (h 3))

-- On an original pivot f is exactly !g. The same output drives all four pins.
theorem common (g : Bool) : Valid g (constant (!g)) := by
  intro w on i j _ne
  have small : ∀ k, patch w i j false false k = true → w k = true := by
    intro k
    unfold patch
    split
    · simp
    · split <;> simp
  have big : ∀ k, w k = true → patch w i j true true k = true := by
    intro k
    unfold patch
    split
    · simp
    · split <;> simp
  cases g
  · suffices h : K (patch w i j false false) = false by
      simp [guard, sub, constant, h, on.1]
    cases e : K (patch w i j false false)
    · rfl
    · have h := (thresholds w).1.mpr
        (Nat.le_trans ((thresholds _).1.mp e) (mass _ w small))
      exact False.elim (Bool.noConfusion (h.symm.trans on.1))
  · suffices h : L (patch w i j true true) = true by
      simp [guard, sub, constant, h, on.2]
    exact (thresholds _).2.mpr
      (Nat.le_trans ((thresholds w).2.mp on.2) (mass w _ big))

def maj (a b c : Bool) := (a && b) || (c && (a || b))
def readout (T : Word → Word) :=
  let t := fun i => T (single i)
  maj (t 0 1) (t 0 2) (t 0 3) &&
  maj (t 1 0) (t 1 2) (t 1 3) &&
  maj (t 2 0) (t 2 1) (t 2 3) &&
  maj (t 3 0) (t 3 1) (t 3 2)

theorem row (a b c : Bool) (ab : ¬(a = false ∧ b = false))
    (ac : ¬(a = false ∧ c = false)) (bc : ¬(b = false ∧ c = false)) :
    maj a b c = true := by
  cases a <;> cases b <;> cases c <;> simp_all [maj]

theorem count : ∀ a b c : Bool, maj a b c = true → 2 ≤ a.toNat + b.toNat + c.toNat := by
  decide

theorem read (g : Bool) (T : Word → Word)
    (mono : ∀ w v, le w v → le (T w) (T v)) (ok : Valid g T) : readout T = !g := by
  cases g
  · have hit (i j k : I) (ij : i ≠ j) (ik : i ≠ k) (jk : j ≠ k) :
        ¬(T (single i) j = false ∧ T (single i) k = false) := by
      rintro ⟨a,b⟩
      obtain ⟨on,conflict⟩ := singles i j k ij ik jk
      exact conflict (by simpa only [sub, a, b, Bool.not_false] using ok _ on j k jk)
    have good (i j k l : I) (ij : i ≠ j) (ik : i ≠ k) (il : i ≠ l)
        (jk : j ≠ k) (jl : j ≠ l) (kl : k ≠ l) :=
      row _ _ _ (hit i j k ij ik jk) (hit i j l ij il jl) (hit i k l ik il kl)
    simp only [readout, Bool.not_false, Bool.and_eq_true]
    repeat' first | constructor | apply good <;> decide
  · have bound (i j : I) (ne : i ≠ j) :
        (T (single i) j).toNat + (T (single j) i).toNat ≤ 1 := by
      obtain ⟨on,li,lj,conflict⟩ := doubles i j ne
      cases e : T (single i) j <;> cases f : T (single j) i <;> try decide
      have a := mono _ _ li j e
      have b := mono _ _ lj i f
      exact False.elim (conflict (by
        simpa only [sub, a, b, Bool.not_true] using ok _ on i j ne))
    change readout T = false
    cases e : readout T with
    | false => rfl
    | true =>
      simp only [readout, Bool.and_eq_true] at e
      obtain ⟨⟨⟨a,b⟩,c⟩,d⟩ := e
      have r0 := count _ _ _ a; have r1 := count _ _ _ b
      have r2 := count _ _ _ c; have r3 := count _ _ _ d
      have b01 := bound 0 1 (by decide); have b02 := bound 0 2 (by decide)
      have b03 := bound 0 3 (by decide); have b12 := bound 1 2 (by decide)
      have b13 := bound 1 3 (by decide); have b23 := bound 2 3 (by decide)
      omega

#print axioms thresholds
#print axioms layers
#print axioms singles
#print axioms doubles
#print axioms common
#print axioms read
end SixLift
