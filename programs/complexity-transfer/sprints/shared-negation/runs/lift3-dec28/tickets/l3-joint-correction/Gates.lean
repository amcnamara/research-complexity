import Mathlib.Tactic

namespace JointCorrection.Gates

open scoped Classical

abbrev Wire (A X : Type) := A → X → Bool
variable {A X : Type} {n : ℕ}

def array (f : Wire A X) : Prop := ∀ a x y, f a x = f a y
def query (f : Wire A X) : Prop := ∀ a b x, f a x = f b x

def available (v : Fin n → Wire A X) (i : Fin n) (f : Wire A X) : Prop :=
  array f ∨ query f ∨ ∃ j, j < i ∧ v j = f

/-- Each index represents a physical gate, with unrestricted reuse of
    previous results. Free inputs may be arbitrary functions of one side. -/
structure Network (A X : Type) (n : ℕ) where
  v : Fin n → Wire A X
  l : Fin n → Wire A X
  r : Fin n → Wire A X
  op : Fin n → Bool → Bool → Bool
  left : ∀ i, available v i (l i)
  right : ∀ i, available v i (r i)
  eval : ∀ i a x, v i a x = op i (l i a x) (r i a x)

variable (G : Network A X n)

def charged (i : Fin n) : Prop :=
  ¬array (G.v i) ∧ ¬query (G.v i) ∧ (array (G.l i) ∨ array (G.r i))

theorem atMostOne (i : Fin n) (h : ¬array (G.v i)) (left : array (G.l i)) :
    ¬array (G.r i) := by
  intro right
  apply h
  intro a x y
  rw [G.eval, G.eval, left a x y, right a x y]

noncomputable def send (x₀ : X) (a : A) (i : {i // charged G i}) : Bool :=
  if array (G.l i.val) then G.l i.val a x₀ else G.r i.val a x₀

theorem replay (x₀ : X) {a b : A} (eq : send G x₀ a = send G x₀ b) :
    ∀ i, ¬array (G.v i) → ∀ x, G.v i a x = G.v i b x := by
  intro i
  induction i using WellFoundedLT.induction with
  | ind i ih =>
    intro mixed x
    by_cases p : query (G.v i)
    · exact p a b x
    have prev (f : Wire A X) (old : available G.v i f) (nf : ¬array f) :
        f a x = f b x := by
      rcases old with ha | hq | ⟨j,lt,rfl⟩
      · exact (nf ha).elim
      · exact hq a b x
      · exact ih j lt nf x
    have el : G.l i a x = G.l i b x := by
      by_cases hl : array (G.l i)
      · have h := congrFun eq ⟨i,mixed,p,Or.inl hl⟩
        rw [hl a x x₀, hl b x x₀]
        simpa only [send, if_pos hl] using h
      exact prev _ (G.left i) hl
    have er : G.r i a x = G.r i b x := by
      by_cases hr : array (G.r i)
      · have nl : ¬array (G.l i) := fun hl => atMostOne G i mixed hl hr
        have h := congrFun eq ⟨i,mixed,p,Or.inr hr⟩
        rw [hr a x x₀, hr b x x₀]
        simpa only [send, if_neg nl] using h
      exact prev _ (G.right i) hr
    rw [G.eval, G.eval, el, er]

/-- Optional pure array outputs of a local decoder can also be sent. -/
theorem price [Fintype A] (x₀ : X) {m : ℕ} (extra : A → Fin m → Bool)
    (separate : ∀ a b, extra a = extra b →
      (∀ i, ¬array (G.v i) → ∀ x, G.v i a x = G.v i b x) → a = b) :
    Fintype.card A ≤ 2 ^ (Fintype.card {i // charged G i} + m) := by
  let code := fun a => (send G x₀ a, extra a)
  have inj : Function.Injective code := by
    intro a b e
    exact separate a b (congrArg Prod.snd e) (replay G x₀ (congrArg Prod.fst e))
  have bound := Fintype.card_le_of_injective code inj
  simpa only [Fintype.card_prod, Fintype.card_fun, Fintype.card_fin,
    Fintype.card_bool, pow_add] using bound

/-- Only unit requests and the zero request are needed. No other
    matrix-vector identities or restrictions on the gates are assumed. -/
theorem columns {s w : ℕ} (D : Network (Fin s → Fin w → Bool) X n)
    (out : Fin s → Fin n) (unit : Fin w → X) (zero : X)
    (atZero : ∀ i a, D.v (out i) a zero = false)
    (atUnit : ∀ i a j, D.v (out i) a (unit j) = a i j) :
    s*w ≤ Fintype.card {i // charged D i} := by
  have bound := price D zero (m := 0) (fun _ _ => false) (by
    intro a b _ h
    funext i j
    have na : ¬array (D.v (out i)) := by
      intro ha
      have t := ha (fun _ _ => true) (unit j) zero
      rw [atUnit, atZero] at t
      contradiction
    rw [← atUnit i a j, ← atUnit i b j]
    exact h (out i) na (unit j))
  simp only [Fintype.card_fun, Fintype.card_fin, Fintype.card_bool,
    ← pow_mul, Nat.add_zero] at bound
  rw [Nat.mul_comm]
  exact (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp bound

/-- Different centers may use different restrictions on the same
    physical gate indices. Only the maximum charge overlap is assumed. -/
theorem overlap {p w Δ : ℕ} (h : Fin p → ℕ)
    (D : ∀ j, Network (Fin (h j) → Fin w → Bool) X n)
    (out : ∀ j, Fin (h j) → Fin n) (unit : Fin w → X) (zero : X)
    (atZero : ∀ j i a, (D j).v (out j i) a zero = false)
    (atUnit : ∀ j i a k, (D j).v (out j i) a (unit k) = a i k)
    (limit : ∀ i, Fintype.card {j // charged (D j) i} ≤ Δ) :
    (∑ j, h j * w) ≤ n * Δ := by
  have per (j : Fin p) := columns (D j) (out j) unit zero (atZero j) (atUnit j)
  calc
    _ ≤ ∑ j, Fintype.card {i // charged (D j) i} :=
      Finset.sum_le_sum fun j _ => per j
    _ = ∑ i, Fintype.card {j // charged (D j) i} := by
      simp only [Fintype.card_subtype, Finset.card_filter]
      exact Finset.sum_comm
    _ ≤ ∑ _ : Fin n, Δ := Finset.sum_le_sum fun i _ => limit i
    _ = _ := by simp

#print axioms overlap
#print axioms atMostOne
#print axioms replay
#print axioms price
#print axioms columns
end JointCorrection.Gates
