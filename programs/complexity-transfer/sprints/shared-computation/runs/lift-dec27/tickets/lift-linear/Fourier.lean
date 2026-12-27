import Mathlib.Algebra.Algebra.Basic
import Mathlib.Algebra.Field.Basic
import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! Local cancellation in a sparse character dictionary. In the application
    A is the commutative algebra of functions on the affine row set after
    translation. The construction of the mask is external. -/
namespace LiftLinear.Spectrum

noncomputable section

variable {G F A : Type} [AddCommGroup G] [Field F] [CommRing A] [Algebra F A]
variable (D : Finset G) (χ : G → A) (L : A →ₗ[F] F)

def sparse (f : A) : Prop := ∃ c : G → F, f = ∑ a ∈ D, c a • χ a

def dark (f : A) : Prop := ∀ a ∈ D, L (χ a * f) = 0

def four (u : G) : Prop :=
  ∃ a ∈ D, ∃ b ∈ D, ∃ c ∈ D, ∃ d ∈ D, u = a+b+c+d

/-- If two terms have nonzero short evaluations and their sum lies in
    the fourfold dictionary, the representative of the sum is short.
    The sign on that representative is the product of the two signs. -/
def closed : Prop :=
  ∀ u v, four D (u+v) → L (χ u) ≠ 0 → L (χ v) ≠ 0 →
    L (χ (u+v)) = L (χ u) * L (χ v)

variable (two : ∀ v : G, v+v=0) (prod : ∀ i j, χ (i+j) = χ i * χ j)
    (hD : closed D χ L)

include two hD in
theorem flip (b t : G) (hb : L (χ b) ≠ 0) (ht : four D t)
    (hs : four D (b+t)) : L (χ (b+t)) = L (χ b) * L (χ t) := by
  by_cases h : L (χ t) = 0
  · rw [h,mul_zero]
    by_contra h'
    have e : b+(b+t)=t := by rw [← add_assoc,two,zero_add]
    have q := hD b (b+t) (by rw [e]; exact ht) hb h'
    rw [e,h] at q
    exact mul_ne_zero hb h' q.symm
  · exact hD b t hs hb h

include prod in
theorem expand (c : G → F) (b : G) (g : A) :
    L (χ b * ((∑ a ∈ D, c a • χ a) * g)) =
      ∑ a ∈ D, c a * L (χ (b+a) * g) := by
  rw [Finset.sum_mul,Finset.mul_sum,map_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [smul_mul_assoc,Algebra.mul_smul_comm,map_smul,smul_eq_mul,prod,mul_assoc]

include two prod hD in
/-- Equation (7), applied to any triple from the dictionary. -/
theorem cancel {f : A} (hf : sparse (F := F) D χ f) (z : dark D χ L f)
    (i j k : G) (hi : i ∈ D) (hj : j ∈ D) (hk : k ∈ D) :
    L (χ (i+j+k) * f) = 0 := by
  obtain ⟨c,rfl⟩ := hf
  let b := i+j+k
  have ex (v : G) :
      L (χ v * ∑ a ∈ D, c a • χ a) = ∑ a ∈ D, c a * L (χ (v+a)) := by
    simpa only [mul_one] using expand D χ L prod c v 1
  rw [ex]
  by_cases he : ∃ d ∈ D, L (χ (b+d)) ≠ 0
  · obtain ⟨d,hd,hn⟩ := he
    have zz := z d hd
    rw [ex] at zz
    calc
      _ = L (χ (b+d)) * ∑ a ∈ D, c a * L (χ (d+a)) := by
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun a ha => ?_
        have eq : b+d+(d+a)=b+a := by
          rw [← add_assoc,add_assoc b d d,two,add_zero]
        have hx : four D (d+a) :=
          ⟨d,hd,a,ha,d,hd,d,hd,by rw [add_assoc (d+a),two,add_zero]⟩
        have hh : four D (b+d+(d+a)) := by
          rw [eq]
          exact ⟨i,hi,j,hj,k,hk,a,ha,rfl⟩
        have r := flip D χ L two hD (b+d) (d+a) hn hx hh
        rw [eq] at r
        change c a * L (χ (b+a)) = _
        rw [r,mul_left_comm]
      _ = 0 := by rw [zz,mul_zero]
  · refine Finset.sum_eq_zero fun a ha => ?_
    have hz : L (χ (b+a)) = 0 := by
      by_contra h
      exact he ⟨a,ha,h⟩
    exact mul_eq_zero_of_right _ hz

include prod in
theorem peel {f g : A} (hf : sparse (F := F) D χ f) (b : G)
    (hg : ∀ a ∈ D, L (χ (b+a) * g) = 0) : L (χ b * (f * g)) = 0 := by
  obtain ⟨c,rfl⟩ := hf
  rw [expand D χ L prod]
  exact Finset.sum_eq_zero fun a ha => by rw [hg a ha,mul_zero]

include two prod hD in
/-- The column is fixed. An unavailable child is the zero function.
    The cover supplies the pointwise polynomial identity. -/
theorem cover (zero : 0 ∈ D) {f g w : A}
    (hf : sparse (F := F) D χ f) (hg : sparse (F := F) D χ g) (hw : sparse (F := F) D χ w)
    (idn : f = f*g + f*w - f*(w*g))
    (zg : dark D χ L g) (zw : dark D χ L w) : dark D χ L f := by
  intro i hi
  have cg := cancel D χ L two prod hD hg zg
  have cw := cancel D χ L two prod hD hw zw
  have h₁ : L (χ i * (f*g)) = 0 :=
    peel D χ L prod hf i (fun j hj => by simpa using cg i j 0 hi hj zero)
  have h₂ : L (χ i * (f*w)) = 0 :=
    peel D χ L prod hf i (fun j hj => by simpa using cw i j 0 hi hj zero)
  have h₃ : L (χ i * (f*(w*g))) = 0 :=
    peel D χ L prod hf i (fun j hj =>
      peel D χ L prod hw (i+j) (fun k hk => cg i j k hi hj hk))
  rw [idn,mul_sub,mul_add,map_sub,map_add,h₁,h₂,h₃,add_zero,sub_zero]

include two prod hD in
/-- Visibility forces an unmasked bit fixed by a sink. The nonempty
    spectrum of the sink and its translate supply i = u+v. -/
theorem terminal {f : A} (hf : sparse (F := F) D χ f) (i u v : G)
    (hu : u ∈ D) (hv : v ∈ D) (eq : i = u+v)
    (hi : L (χ i) ≠ 0) (fixed : F) (holds : χ i * f = fixed • f)
    (live : ¬ dark D χ L f) : L (χ i) = fixed := by
  classical
  unfold dark at live
  obtain ⟨d,hh⟩ := not_forall.mp live
  obtain ⟨hd,nz⟩ := _root_.not_imp.mp hh
  have trans : L (χ (i+d) * f) = L (χ i) * L (χ d * f) := by
    obtain ⟨c,rfl⟩ := hf
    have ex (w : G) :
        L (χ w * ∑ a ∈ D, c a • χ a) = ∑ a ∈ D, c a * L (χ (w+a)) := by
      simpa only [mul_one] using expand D χ L prod c w 1
    rw [ex, ex, Finset.mul_sum]
    refine Finset.sum_congr rfl fun a ha => ?_
    have hx : four D (d+a) :=
      ⟨d,hd,a,ha,d,hd,d,hd,by rw [add_assoc (d+a),two,add_zero]⟩
    have hh : four D (i+(d+a)) := ⟨u,hu,v,hv,d,hd,a,ha,by rw [eq,add_assoc (u+v)]⟩
    rw [add_assoc i d a,flip D χ L two hD i (d+a) hi hx hh,mul_left_comm]
  have ht : L (χ (i+d) * f) = fixed * L (χ d * f) := by
    rw [add_comm,prod,mul_assoc,holds,Algebra.mul_smul_comm,map_smul,smul_eq_mul]
  exact mul_right_cancel₀ nz (trans.symm.trans ht)

/-- A representation system with additive combination and multiplicative
    signs. 'small' includes disjointness from the mask. The gap property
    only needs to apply to four-term sums. -/
theorem from_representatives {U : Type} [Add U] (rep : U → G) (sign : U → F)
    (add : ∀ r s, rep (r+s) = rep r + rep s)
    (mul : ∀ r s, sign (r+s) = sign r * sign s)
    (small : U → Prop) (gap : ∀ r s, small r → small s →
      four D (rep (r+s)) → small (r+s))
    (val : ∀ r, small r → L (χ (rep r)) = sign r)
    (nz : ∀ a, L (χ a) ≠ 0 → ∃ r, small r ∧ rep r = a) : closed D χ L := by
  intro u v hv hu hw
  obtain ⟨r,h₁,rfl⟩ := nz u hu
  obtain ⟨s,h₂,rfl⟩ := nz v hw
  rw [← add,val _ (gap r s h₁ h₂ (by rw [add]; exact hv)),mul,val r h₁,val s h₂]

#print axioms LiftLinear.Spectrum.from_representatives
#print axioms LiftLinear.Spectrum.terminal
#print axioms LiftLinear.Spectrum.cancel
#print axioms LiftLinear.Spectrum.cover
end
end LiftLinear.Spectrum
