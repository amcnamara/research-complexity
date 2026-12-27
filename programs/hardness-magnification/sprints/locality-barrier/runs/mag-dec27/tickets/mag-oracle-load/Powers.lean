import Mathlib.LinearAlgebra.Vandermonde
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Tactic.Ring

/- The three power blocks after scalar extension. A linear constraint
   on coefficients tests a polynomial on every point in the list.
   The field, list and the three constraint maps are arbitrary. -/
namespace LoadPowers
open Finset
noncomputable section

variable {K : Type} [Field K] {d t n m : ℕ}

def valAt (p : Fin m → K) (x : K) : K :=
  ∑ i, p i * x ^ (i : ℕ)

def pos (j : Fin t) (a : Fin (d*t+1)) : Fin (d*t+t) :=
  ⟨(a : ℕ) + (j : ℕ), by omega⟩

def shift (d : ℕ) (j : Fin t) :
    (Fin (d*t+1) → K) →ₗ[K] (Fin (d*t+t) → K) where
  toFun p i := ∑ a, if pos j a = i then p a else 0
  map_add' p q := by
    funext i
    simp only [Pi.add_apply, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun a _ => by split <;> simp
  map_smul' c p := by
    funext i
    simp only [Pi.smul_apply, RingHom.id_apply, smul_eq_mul, Finset.mul_sum]
    exact Finset.sum_congr rfl fun a _ => by split <;> simp

theorem shift_val (j : Fin t) (p : Fin (d*t+1) → K) (x : K) :
    valAt (shift d j p) x = valAt p x * x ^ (j : ℕ) := by
  simp only [valAt, shift, LinearMap.coe_mk, AddHom.coe_mk, Finset.sum_mul]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro a _
  simp [ite_mul, pos, pow_add, mul_assoc]

theorem choose_poly (C : (Fin (d*t+t) → K) →ₗ[K] (Fin d → K)) :
    ∃ p : Fin (d*t+1) → K, p ≠ 0 ∧ ∀ j : Fin t, C (shift d j p) = 0 := by
  let A : (Fin (d*t+1) → K) →ₗ[K] (Fin t → Fin d → K) :=
    LinearMap.pi fun j => C.comp (shift d j)
  by_contra h
  have inj : Function.Injective A := by
    apply LinearMap.ker_eq_bot.mp
    apply LinearMap.ker_eq_bot'.mpr
    intro p hp
    exact by_contra fun hn => h ⟨p, hn, fun j => congrFun hp j⟩
  have sz := LinearMap.finrank_le_finrank_of_injective inj
  simp [Module.finrank_pi, Module.finrank_pi_fintype, Nat.mul_comm t d] at sz

open scoped Classical in
theorem root_bound {a : Fin n → K} (ha : Function.Injective a)
    {p : Fin (m+1) → K} (hp : p ≠ 0) :
    (univ.filter (fun i => valAt p (a i) = 0)).card ≤ m := by
  classical
  let S := univ.filter (fun i => valAt p (a i) = 0)
  by_contra! too_many
  have size : Fintype.card (Fin (m+1)) ≤ Fintype.card ↥S := by
    rw [Fintype.card_fin, Fintype.card_coe]
    exact too_many
  obtain ⟨e⟩ := Function.Embedding.nonempty_of_card_le size
  let f : Fin (m+1) → K := fun j => a (e j).val
  have hf : Function.Injective f := ha.comp (Subtype.val_injective.comp e.injective)
  exact hp (Matrix.eq_zero_of_forall_index_sum_mul_pow_eq_zero hf
    (fun j => (Finset.mem_filter.mp (e j).property).2))


theorem digits {j : ℕ} (ht : 0 < t) (hj : j < t^3) :
    ∃ a b c : Fin t, j = a.val + t*b.val + t^2*c.val := by
  have h₁ : j/t < t^2 := (Nat.div_lt_iff_lt_mul ht).2 (by simpa [pow_succ] using hj)
  have h₂ : j/t/t < t := (Nat.div_lt_iff_lt_mul ht).2 (by simpa [pow_two] using h₁)
  refine ⟨⟨j%t,Nat.mod_lt _ ht⟩, ⟨j/t%t,Nat.mod_lt _ ht⟩, ⟨j/t/t,h₂⟩, ?_⟩
  change j = j%t + t*(j/t%t) + t^2*(j/t/t)
  calc
    j = j%t + t*(j/t) := (Nat.mod_add_div j t).symm
    _ = j%t + t*(j/t%t + t*(j/t/t)) :=
      congrArg (fun z => j%t + t*z) (Nat.mod_add_div (j/t) t).symm
    _ = _ := by ring

/-- After scalar extension, no three d-equation systems can force the
    sum of the products of evaluations to vanish on the specified list. -/
theorem no_box (ht : 0 < t) (many : 3*(d*t) < n) (few : n ≤ t^3)
    (x : Fin n → K) (h₀ : Function.Injective x)
    (h₁ : Function.Injective (fun i => x i ^ t))
    (h₂ : Function.Injective (fun i => x i ^ (t^2)))
    (A B C : (Fin (d*t+t) → K) →ₗ[K] (Fin d → K)) :
    ∃ u v w : Fin (d*t+t) → K, A u = 0 ∧ B v = 0 ∧ C w = 0 ∧
      (∑ i, valAt u (x i) * valAt v (x i ^ t) * valAt w (x i ^ (t^2))) ≠ 0 := by
  classical
  obtain ⟨p,hp,pa⟩ := choose_poly A
  obtain ⟨q,hq,qb⟩ := choose_poly B
  obtain ⟨r,hr,rc⟩ := choose_poly C
  let z : Fin n → K := fun i =>
    valAt p (x i) * valAt q (x i ^ t) * valAt r (x i ^ (t^2))
  by_contra fail
  have zero : z = 0 := by
    apply Matrix.eq_zero_of_forall_pow_sum_mul_pow_eq_zero h₀
    intro j
    obtain ⟨a,b,c,e⟩ := digits ht (lt_of_lt_of_le j.isLt few)
    have vanish : (∑ i, valAt (shift d a p) (x i) * valAt (shift d b q) (x i ^ t) *
        valAt (shift d c r) (x i ^ (t^2))) = 0 :=
      by_contra fun ne => fail ⟨_,_,_,pa a,qb b,rc c,ne⟩
    rw [← vanish]
    apply sum_congr rfl
    intro i _
    simp only [z, shift_val, e, pow_add, pow_mul]
    ring
  let P := univ.filter (fun i => valAt p (x i) = 0)
  let Q := univ.filter (fun i => valAt q (x i ^ t) = 0)
  let R := univ.filter (fun i => valAt r (x i ^ (t^2)) = 0)
  have cover : univ ⊆ P ∪ Q ∪ R := by
    intro i _
    have zi : z i = 0 := congrFun zero i
    simpa only [P,Q,R,mem_union,mem_filter,mem_univ,true_and] using
      (show (valAt p (x i) = 0 ∨ valAt q (x i ^ t) = 0) ∨
             valAt r (x i ^ (t^2)) = 0 from by
        simpa only [z, mul_eq_zero] using zi)
  have bound : n ≤ 3*(d*t) := calc
    n = (univ : Finset (Fin n)).card := by simp
    _ ≤ (P ∪ Q ∪ R).card := card_le_card cover
    _ ≤ (P ∪ Q).card + R.card := card_union_le _ _
    _ ≤ (P.card + Q.card) + R.card := Nat.add_le_add_right (card_union_le _ _) _
    _ ≤ (d*t + d*t) + d*t :=
      Nat.add_le_add (Nat.add_le_add (root_bound h₀ hp) (root_bound h₁ hq)) (root_bound h₂ hr)
    _ = 3*(d*t) := by omega
  exact (Nat.not_le_of_lt many) bound


section Binary
variable {F ι : Type} [Field F] [Algebra F K] [Fintype ι]

/-- The transpose of the feature array. The argument C can also be
    one row of linear constraints on the binary coefficients. -/
def combine (b : Basis ι F K) (C : Fin m → ι → F)
    (p : Fin m → K) : K := ∑ a, ∑ i, C a i • (p a * b i)

def pull (b : Basis ι F K) (C : Fin d → Fin m → ι → F) :
    (Fin m → K) →ₗ[K] (Fin d → K) where
  toFun p l := combine b (C l) p
  map_add' u v := by
    funext l
    simp [combine, add_mul, smul_add, Finset.sum_add_distrib]
  map_smul' c u := by
    funext l
    simp [combine, mul_assoc, Finset.mul_sum, mul_smul_comm]

def testRow (y C : Fin m → ι → F) : F := ∑ a, ∑ i, C a i * y a i

def project (b : Basis ι F K) (f : K →ₗ[F] F) (u : Fin m → K) :
    Fin m → ι → F := fun a i => f (u a * b i)

theorem project_row (b : Basis ι F K) (f : K →ₗ[F] F)
    (u : Fin m → K) (C : Fin m → ι → F) :
    testRow (project b f u) C = f (combine b C u) := by
  simp [testRow, project, combine, map_sum]

def features (b : Basis ι F K) (m : ℕ) (x : K) : Fin m → ι → F :=
  fun a i => b.repr (x ^ (a : ℕ)) i

theorem project_val (b : Basis ι F K) (f : K →ₗ[F] F)
    (u : Fin m → K) (x : K) :
    testRow (project b f u) (features b m x) = f (valAt u x) := by
  rw [project_row]
  congr 1
  unfold combine valAt
  apply Finset.sum_congr rfl
  intro a _
  simp only [features, ← mul_smul_comm, ← Finset.mul_sum, b.sum_repr]

theorem project_zero (b : Basis ι F K) {C : Fin d → Fin m → ι → F}
    {u : Fin m → K} (h : pull b C u = 0) (f : K →ₗ[F] F) :
    ∀ l, testRow (project b f u) (C l) = 0 := by
  intro l
  have z : combine b (C l) u = 0 := congrFun h l
  rw [project_row, z, map_zero]

theorem expand_left (b : Basis ι F K) (u v : Fin n → K)
    (h : ∀ f : K →ₗ[F] F, (∑ i, f (u i) • v i) = 0) :
    (∑ i, u i * v i) = 0 := by
  calc
    _ = ∑ i, ∑ j, b j * (b.coord j (u i) • v i) := by
      apply Finset.sum_congr rfl
      intro i _
      simp only [Basis.coord_apply, mul_smul_comm, ← smul_mul_assoc,
        ← Finset.sum_mul, b.sum_repr]
    _ = ∑ j, b j * (∑ i, b.coord j (u i) • v i) := by
      rw [Finset.sum_comm]
      simp only [Finset.mul_sum]
    _ = 0 := by simp only [h, mul_zero, sum_const_zero]

theorem expand_three (b : Basis ι F K) (u v w : Fin n → K)
    (h : ∀ f g l : K →ₗ[F] F, (∑ i, f (u i) * g (v i) * l (w i)) = 0) :
    (∑ i, u i * v i * w i) = 0 := by
  simp only [mul_assoc]
  apply expand_left b u (fun i => v i * w i)
  intro f
  simp only [← mul_smul_comm]
  apply expand_left b v (fun i => f (u i) • w i)
  intro g
  apply b.repr.injective
  ext j
  simpa only [map_zero, map_sum, Finsupp.finset_sum_apply, map_smul,
    Finsupp.smul_apply, smul_eq_mul, Basis.coord_apply, Finsupp.zero_apply,
    mul_assoc, mul_left_comm, mul_comm] using h f g (b.coord j)

/-- Over a base field F, in particular the binary field, no three
    lists of d linear constraints can kill the trilinear tensor on
    the packed powers, for any choice of a basis for K over F. -/
theorem packed_no_box (b : Basis ι F K)
    (ht : 0 < t) (many : 3*(d*t) < n) (few : n ≤ t^3)
    (x : Fin n → K) (h₀ : Function.Injective x)
    (h₁ : Function.Injective (fun i => x i ^ t))
    (h₂ : Function.Injective (fun i => x i ^ (t^2)))
    (A B C : Fin d → Fin (d*t+t) → ι → F) :
    let D := d*t+t
    ∃ u v w : Fin D → ι → F,
      (∀ l, testRow u (A l) = 0) ∧ (∀ l, testRow v (B l) = 0) ∧
      (∀ l, testRow w (C l) = 0) ∧
      (∑ i, testRow u (features b D (x i)) * testRow v (features b D (x i ^ t)) *
          testRow w (features b D (x i ^ (t^2)))) ≠ 0 := by
  dsimp only
  obtain ⟨p,q,r,pa,qb,rc,ne⟩ :=
    no_box ht many few x h₀ h₁ h₂ (pull b A) (pull b B) (pull b C)
  by_contra fail
  apply ne
  apply expand_three b (fun i => valAt p (x i)) (fun i => valAt q (x i ^ t))
    (fun i => valAt r (x i ^ (t^2)))
  intro f g l
  by_contra nz
  apply fail
  refine ⟨project b f p, project b g q, project b l r, project_zero b pa f,
    project_zero b qb g, project_zero b rc l, ?_⟩
  simpa only [project_val] using nz

#print axioms expand_three
#print axioms packed_no_box
end Binary

#print axioms shift_val
#print axioms choose_poly
#print axioms root_bound
#print axioms digits
#print axioms no_box

end
end LoadPowers
