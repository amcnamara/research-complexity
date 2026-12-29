import Std

/- Arithmetic for every lifted boundary cycle. No regularity or choice of
   positive determinant is needed. Use D = 2E for all moduli dividing E. -/
namespace CoverProducts

theorem lifted_det {r E D d : Int} (hr : r ≠ 0)
    (cycle : r ∣ E) (period : E * D ∣ d) :
    r * (d / r) = d ∧ D ∣ d / r := by
  obtain ⟨e, rfl⟩ := cycle
  obtain ⟨a, rfl⟩ := period
  rw [Int.mul_assoc r e D, Int.mul_assoc r (e * D) a,
      Int.mul_ediv_cancel_left _ hr]
  exact ⟨rfl, ⟨e * a, by rw [Int.mul_comm e D, Int.mul_assoc]⟩⟩

/-- Change from the old preferred surgery basis to the new one.
    q is the coefficient of the old slope and d the determinant
    before division by the boundary cycle length. -/
theorem preferred {B E D : Int} (hB : E * D ∣ B) :
    let q := 1 + 15 * B
    let d := -225 * B
    q * 15 + d = 15 ∧ E * D ∣ q - 1 ∧
    q * (1 - 15 * B) - d * B = 1 ∧ E * D ∣ d := by
  dsimp
  refine ⟨by omega, ?_, ?_, Int.dvd_trans hB (Int.dvd_mul_left _ _)⟩
  · rw [Int.add_comm, Int.add_sub_cancel]
    exact Int.dvd_trans hB (Int.dvd_mul_left _ _)
  · rw [Int.mul_sub, Int.mul_one, Int.add_mul, Int.one_mul,
        Int.mul_assoc 15 B (15 * B), Int.mul_left_comm B 15 B,
        ← Int.mul_assoc 15 15, Int.mul_assoc (-225) B B]
    omega

/-- In the cyclic H² of a local double modulo 2n, a skew square
    represented by z reduces to zero modulo n. -/
theorem local_square {n z : Int} (skew : 2 * n ∣ z + z) : n ∣ z := by
  obtain ⟨a, ha⟩ := skew
  refine ⟨a, Int.eq_of_mul_eq_mul_left (a := 2) (by decide) ?_⟩
  rw [Int.mul_assoc] at ha
  omega

/-- The common exterior has H₁ = X. Filled H₁ is A or B, and H²
    is U or V. The two PD maps cap with the respective orientations. -/
structure Comparison where
  X : Type
  A : Type
  B : Type
  U : Type
  V : Type
  fill : X → A
  fill' : X → B
  onto : ∀ a, ∃ x, fill x = a
  J : A → B
  common : ∀ x, J (fill x) = fill' x
  pd : U → A
  pd' : V → B
  detect : ∀ v w, pd' v = pd' w → v = w
  I : U → V
  dual : ∀ u, pd' (I u) = J (pd u)

variable {S T : Comparison}

/-- Transfers sum all lifts. The two rows express compatibility with
    filling and cap product, respectively. -/
structure SheetMap (S T : Comparison) where
  exterior : T.X → S.X
  tr : T.A → S.A
  tr' : T.B → S.B
  pull : T.U → S.U
  pull' : T.V → S.V
  lifts : ∀ x, tr (T.fill x) = S.fill (exterior x)
  lifts' : ∀ x, tr' (T.fill' x) = S.fill' (exterior x)
  cap : ∀ u, S.pd (pull u) = tr (T.pd u)
  cap' : ∀ v, S.pd' (pull' v) = tr' (T.pd' v)

theorem transfer (f : SheetMap S T) (a : T.A) :
    S.J (f.tr a) = f.tr' (T.J a) := by
  obtain ⟨x, rfl⟩ := T.onto a
  rw [f.lifts, S.common, T.common, f.lifts']

theorem natural_two (f : SheetMap S T) (u : T.U) :
    S.I (f.pull u) = f.pull' (T.I u) := by
  apply S.detect
  rw [S.dual, f.cap, f.cap', T.dual, transfer]

#print axioms lifted_det
#print axioms preferred
#print axioms local_square
#print axioms transfer
#print axioms natural_two
end CoverProducts
