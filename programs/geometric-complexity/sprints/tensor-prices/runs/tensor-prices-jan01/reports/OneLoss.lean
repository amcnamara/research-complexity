import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Sum
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Shared row functions for a block with at most one exceptional position.
The two residual recurrences are from tp-shift/Blocks.lean, 834f22378.
Here both residuals must use one and the same list of row functions. -/
namespace OneLoss
noncomputable section

variable {I J : Type} {n : ℕ}

structure Rows (I : Type) where
  tag : Type
  finite : Fintype tag
  u : tag → I → ℝ
  pos : ∀ i x, 0 ≤ u i x

attribute [instance] Rows.finite

def Fits (R : Rows I) (M : I → J → ℝ) : Prop :=
  ∃ v : R.tag → J → ℝ, (∀ i y, 0 ≤ v i y) ∧ ∀ x y, M x y = ∑ i, R.u i x * v i y

def Rows.size (R : Rows I) := Fintype.card R.tag

def append (P Q : Rows I) : Rows I where
  tag := P.tag ⊕ Q.tag
  finite := inferInstance
  u := Sum.elim P.u Q.u
  pos := by rintro (i | i) x; exacts [P.pos i x, Q.pos i x]

def front (P : Rows I) (Q : Rows (Fin n → I)) : Rows (Fin (n+1) → I) where
  tag := P.tag × Q.tag
  finite := inferInstance
  u t x := P.u t.1 (x 0) * Q.u t.2 (x ∘ Fin.succ)
  pos _ _ := mul_nonneg (P.pos _ _) (Q.pos _ _)

def unitRows (I : Type) : Rows (Fin 0 → I) :=
  ⟨Unit, inferInstance, fun _ _ => 1, fun _ _ => zero_le_one⟩

def ordinary (R : Rows I) : (p : ℕ) → Rows (Fin p → I)
  | 0 => unitRows I
  | p+1 => front R (ordinary R p)

def shared (R E : Rows I) : (p : ℕ) → Rows (Fin p → I)
  | 0 => unitRows I
  | p+1 => append (front R (shared R E p)) (front E (ordinary R p))

theorem sizeOrdinary (R : Rows I) (p : ℕ) : (ordinary R p).size = R.size ^ p := by
  induction p with
  | zero => exact Fintype.card_unit
  | succ p ih =>
    rw [ordinary, pow_succ', ← ih]
    exact Fintype.card_prod _ _

theorem sizeShared (R E : Rows I) (p : ℕ) :
    (shared R E (p+1)).size = R.size^(p+1) + (p+1)*E.size*R.size^p := by
  have step (j : ℕ) : (shared R E (j+1)).size =
      R.size * (shared R E j).size + E.size * (ordinary R j).size := by
    rw [shared]
    change Fintype.card ((_ × _) ⊕ (_ × _)) = _
    rw [Fintype.card_sum, Fintype.card_prod, Fintype.card_prod]
    rfl
  induction p with
  | zero =>
    rw [step, sizeOrdinary, shared]
    have ho : (unitRows I).size = 1 := Fintype.card_unit
    simp [ho]
  | succ p ih =>
    rw [step, ih, sizeOrdinary, pow_succ _ (p+1), pow_succ _ p]
    ring

variable {P Q : Rows I} {A B : I → J → ℝ}

theorem Fits.padLeft (h : Fits P A) (Q : Rows I) : Fits (append P Q) A := by
  obtain ⟨v,hv,e⟩ := h
  refine ⟨Sum.elim v (fun _ _ => 0), ?_, ?_⟩
  · rintro (i | i) y
    exacts [hv i y, le_refl _]
  · intro x y
    simp [append, Fintype.sum_sum_type, e]

theorem Fits.padRight (h : Fits Q A) (P : Rows I) : Fits (append P Q) A := by
  obtain ⟨v,hv,e⟩ := h
  refine ⟨Sum.elim (fun _ _ => 0) v, ?_, ?_⟩
  · rintro (i | i) y
    exacts [le_refl _, hv i y]
  · intro x y
    simp [append, Fintype.sum_sum_type, e]

theorem Fits.add (h : Fits P A) (g : Fits P B) :
    Fits P (fun x y => A x y + B x y) := by
  obtain ⟨v,hv,e⟩ := h
  obtain ⟨u,hu,f⟩ := g
  exact ⟨fun i y => v i y + u i y, fun i y => add_nonneg (hv i y) (hu i y),
    fun x y => by simp [mul_add, Finset.sum_add_distrib, e, f]⟩

theorem Fits.scale (h : Fits P A) {c : ℝ} (hc : 0 ≤ c) :
    Fits P (fun x y => c * A x y) := by
  obtain ⟨v,hv,e⟩ := h
  refine ⟨fun i y => c * v i y, fun _ _ => mul_nonneg hc (hv _ _), ?_⟩
  intro x y
  simp only [e, Finset.mul_sum, mul_left_comm c]

def cons (M : I → J → ℝ) (F : (Fin n → I) → (Fin n → J) → ℝ)
    (x : Fin (n+1) → I) (y : Fin (n+1) → J) : ℝ :=
  M (x 0) (y 0) * F (x ∘ Fin.succ) (y ∘ Fin.succ)

theorem Fits.cons {W : Rows (Fin n → I)} {F : (Fin n → I) → (Fin n → J) → ℝ}
    (h : Fits P A) (g : Fits W F) : Fits (front P W) (OneLoss.cons A F) := by
  obtain ⟨v,hv,e⟩ := h
  obtain ⟨u,hu,f⟩ := g
  refine ⟨fun t y => v t.1 (y 0) * u t.2 (y ∘ Fin.succ),
    fun _ _ => mul_nonneg (hv _ _) (hu _ _), ?_⟩
  intro x y
  simp only [OneLoss.cons, e, f, front, Fintype.sum_prod_type, Finset.sum_mul, Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  ring

def power (M : I → J → ℝ) (p : ℕ) (x : Fin p → I) (y : Fin p → J) : ℝ :=
  ∏ i, M (x i) (y i)

theorem powerStep (M : I → J → ℝ) (p : ℕ) :
    power M (p+1) = cons M (power M p) := by
  funext x y
  exact Fin.prod_univ_succ _

theorem unitFits (M : I → J → ℝ) : Fits (unitRows I) (power M 0) := by
  refine ⟨fun _ _ => 1, fun _ _ => zero_le_one, ?_⟩
  intro x y
  simp [power, unitRows]

theorem Fits.ordinary (h : Fits P A) (p : ℕ) :
    Fits (OneLoss.ordinary P p) (power A p) := by
  induction p with
  | zero => exact unitFits _
  | succ p ih => rw [powerStep]; exact h.cons ih

theorem Fits.shared (h : Fits P A) (E : Rows I) (p : ℕ) :
    Fits (OneLoss.shared P E p) (power A p) := by
  induction p with
  | zero => exact unitFits _
  | succ p ih => rw [powerStep]; exact (h.cons ih).padLeft _

def shifted (A B : I → J → ℝ) (e : ℝ) := fun x y => A x y - e * B x y

def lo (A B : I → J → ℝ) (e : ℝ) (p : ℕ) :=
  fun x y => power (shifted A B e) p x y - (1-p*e)*power A p x y

def hi (A B : I → J → ℝ) (e : ℝ) (p : ℕ) :=
  fun x y => power A p x y - power (shifted A B e) p x y

/-- A-B splits as one exceptional column plus a column in the old cone. -/
theorem gaps {D R : I → J → ℝ} {e : ℝ}
    (a : Fits P A) (b : Fits P B) (r : Fits P R) (d : Fits Q D)
    (split : ∀ i j, A i j - B i j = D i j + R i j)
    (he : 0 ≤ e) (bound : (n:ℝ)*e ≤ 1) :
    Fits (shared P Q n) (lo A B e n) ∧ Fits (shared P Q n) (hi A B e n) := by
  induction n with
  | zero =>
    have z : Fits (shared P Q 0) (fun (_ : Fin 0 → I) (_ : Fin 0 → J) => 0) :=
      ⟨fun _ _ => 0, fun _ _ => le_refl _, by simp⟩
    constructor <;> convert z using 1 <;> funext x y <;> simp [lo, hi, power]
  | succ n ih =>
    have h : (n:ℝ)*e ≤ 1 := by push_cast at bound; nlinarith
    obtain ⟨l,u⟩ := ih h
    have z := a.shared Q n
    have t : Fits (shared P Q (n+1)) (cons (fun i j => A i j - B i j) (power A n)) := by
      have joined := ((d.cons (a.ordinary n)).padRight (front P (shared P Q n))).add
        ((r.cons z).padLeft _)
      rw [shared]
      convert joined using 1
      funext x y
      simp [cons, split, add_mul]
    constructor
    · have paid := (((a.cons l).padLeft (front Q (ordinary P n))).add
        (((b.cons u).padLeft _).scale he)).add (t.scale he)
      convert paid using 1
      funext x y
      simp only [lo, hi, powerStep, cons, shifted, Nat.cast_succ]
      ring
    · have h' := mul_nonneg he (sub_nonneg.mpr h)
      have paid := (((a.cons u).padLeft (front Q (ordinary P n))).add
        (((b.cons l).padLeft _).scale he)).add (((b.cons z).padLeft _).scale h')
      convert paid using 1
      funext x y
      simp only [lo, hi, powerStep, cons, shifted]
      ring

/-- T is the actual deficit. B is the deficit of the dominating replacement.
C is the translated column at that replacement. Only T-B uses extra rows. -/
theorem block {T C : I → J → ℝ} {e : ℝ}
    (t : Fits P T) (b : Fits P B) (c : Fits P C)
    (d : Fits Q (fun i j => T i j - B i j)) (he : 0 ≤ e) (bound : (n:ℝ)*e ≤ 1) :
    Fits (shared P Q n) (power (fun i j => T i j + e * (C i j - B i j)) n) := by
  have a := t.add (c.scale he)
  have g := (gaps a b (c.scale he) d (by intros; ring) he bound).1
  have total := ((a.shared Q n).scale (sub_nonneg.mpr bound)).add g
  convert total using 1
  funext x y
  simp only [lo, add_sub_cancel, shifted, mul_sub, ← add_sub_assoc]
  rfl

/-- All column mixtures of the same nonnegative table retain its row functions. -/
theorem Fits.columns {K : Type} [Fintype K] {T : I → K → ℝ} (t : Fits P T)
    (f : K → J → ℝ) (hf : ∀ z j, 0 ≤ f z j) :
    Fits P (fun i j => ∑ z, T i z * f z j) := by
  obtain ⟨v,hv,eq⟩ := t
  refine ⟨fun s j => ∑ z, v s z * f z j,
    fun _ _ => Finset.sum_nonneg (fun _ _ => mul_nonneg (hv _ _) (hf _ _)), ?_⟩
  intro i j
  simp only [eq, Finset.sum_mul, Finset.mul_sum, mul_assoc]
  exact Finset.sum_comm

#print axioms Fits.columns
#print axioms gaps
#print axioms block
#print axioms sizeShared
end
end OneLoss
