import Mathlib.Tactic

namespace LiftThree.Guard.Names

open Module LinearMap

variable {F A V Y Z : Type} [Field F]
variable [AddCommGroup A] [Module F A] [AddCommGroup V] [Module F V]
variable [AddCommGroup Y] [Module F Y] [AddCommGroup Z] [Module F Z]

omit [AddCommGroup Z] [Module F Z] in
/-- Coordinates agreeing on every base unit give the same functional.
    Here W is the linear space of input normals, and the chosen lift
    to functionals on the output need only recover the normals on Q. -/
theorem namesSeparate (W : Z → V →ₗ[F] F) (Q : V →ₗ[F] Y)
    (names : A →ₗ[F] Y) (psi : Z → Y →ₗ[F] F) (hw : Function.Injective W)
    (hn : Function.Surjective names)
    (lifted : ∀ z, (psi z).comp Q = W z) :
    Function.Injective (fun z => (psi z).comp names) := by
  intro z t eq
  have e : psi z = psi t := by
    ext y
    obtain ⟨x, rfl⟩ := hn y
    exact DFunLike.congr_fun eq x
  apply hw
  rw [← lifted z, ← lifted t, e]

/-- Any later hit at the same name would induce the forbidden early hit. -/
theorem missed (pool : Set V) (Q : V →ₗ[F] Y) (L : Y →ₗ[F] F)
    (W : V →ₗ[F] F) (early : L.comp Q = W) (killed : ∀ x ∈ pool, W x = 0)
    (y : Y) (bad : L y ≠ 0) (Q' : V →ₗ[F] Z) (pi : Z →ₗ[F] Y)
    (proj : pi.comp Q' = Q) (z : Z) (name : pi z = y) :
    ∀ x ∈ pool, Q' x ≠ z := by
  intro x hx hit
  apply bad
  calc
    L y = L (pi (Q' x)) := by rw [hit, name]
    _ = L (Q x) := by rw [← proj]; rfl
    _ = W x := by rw [← early]; rfl
    _ = 0 := killed x hx

theorem terminalRank (M g x r w m : ℕ) (rank : M ≤ r + 7*g)
    (upper : x < M+g) (lower : M ≤ w)
    (guard : r + w ≤ m + x) : M - 8*g ≤ m := by omega

theorem charge (d J R B : ℕ) (hR : 8*J*R ≤ d) (hB : 8*B ≤ d) :
    4*(B+J*R) ≤ d := by
  nlinarith

/-- Keep the factor log n in the exponent of the inner error. -/
theorem innerExponent (s h u c B : ℕ)
    (cap : s < 256*c*(h+1)*(B+1)) (hB : 1 ≤ B)
    (height : h+1 ≤ 2*u) :
    s ≤ 1024*c*(u*B) := by
  have hd : B+1 ≤ 2*B := by omega
  calc
    _ ≤ 256*c*(h+1)*(B+1) := cap.le
    _ ≤ 256*c*(2*u)*(2*B) := by gcongr
    _ = _ := by ring

/-- A quotient retaining the early coordinates cannot repair a larger
    loss by adding a smaller auxiliary space, even for an adaptive list. -/
theorem auxiliary [FiniteDimensional F V] [FiniteDimensional F Y]
    [FiniteDimensional F Z]
    (data : V →ₗ[F] Y) (aux : Z →ₗ[F] Y) (k : ℕ)
    (deficit : finrank F (range data) + k ≤ finrank F Y)
    (small : finrank F Z < k) :
    ∃ y : Y, ∀ x z, data x + aux z ≠ y := by
  let T := (range data).subtype.coprod aux
  have h : finrank F (range T) < finrank F Y := by
    have a := LinearMap.finrank_range_le T
    rw [Module.finrank_prod] at a
    omega
  by_contra! hc
  have hsur : Function.Surjective T := by
    intro y
    obtain ⟨x, z, e⟩ := hc y
    exact ⟨(⟨data x, ⟨x,rfl⟩⟩,z),e⟩
  rw [range_eq_top.mpr hsur, finrank_top] at h
  exact lt_irrefl _ h

#print axioms auxiliary
#print axioms namesSeparate
#print axioms missed
#print axioms terminalRank
#print axioms charge
#print axioms innerExponent

end LiftThree.Guard.Names
