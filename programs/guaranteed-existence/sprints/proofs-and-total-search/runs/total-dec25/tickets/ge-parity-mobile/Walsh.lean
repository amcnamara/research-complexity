import Rare
import Mathlib.LinearAlgebra.Dual.Lemmas

/-! A direct proof of the Walsh isometry for the padded binary rows,
and the exact characterization of characters on an observation cell. -/
namespace Mobile
open Module Finset
open scoped Classical
noncomputable section
attribute [local instance] Fintype.ofFinite
variable {t : ℕ} {E : Type} [AddCommGroup E] [Module K E] [Finite E]

def sign (a : K) : ℝ := if a = 0 then 1 else -1

theorem sign_add (a b : K) : sign (a+b) = sign a * sign b := by
  have e : ∀ a b : K, a+b = 0 ↔ (a = 0 ↔ b = 0) := by decide
  by_cases h : a = 0 <;> by_cases g : b = 0 <;> simp [sign,e,h,g]

def read (b : Bool) (v : Pair) : K := if b then v.1 else v.2

theorem read_add (b : Bool) (u v : Pair) : read b (u+v) = read b u + read b v := by
  cases b <;> rfl

def walsh (ξ : Freq t E) (x : Input t E) : ℝ :=
  ∏ i, ∏ b, sign (read b (x i (ξ i b)))

omit [Finite E] in
theorem freq_add (ξ η : Freq t E) (x : Input t E) :
    walsh (ξ+η) x = walsh ξ x * walsh η x := by
  simp only [walsh,Pi.add_apply,map_add,read_add,sign_add,prod_mul_distrib]

omit [Finite E] in
theorem row_add (ξ : Freq t E) (x y : Input t E) :
    walsh ξ (x+y) = walsh ξ x * walsh ξ y := by
  simp only [walsh,Pi.add_apply,LinearMap.add_apply,read_add,sign_add,prod_mul_distrib]

theorem delta (x y : Input t E) :
    (∑ ξ, walsh ξ x * walsh ξ y) = if x = y then (Fintype.card (Freq t E) : ℝ) else (0:ℝ) := by
  by_cases e : x = y
  · subst y
    have same (ξ : Freq t E) : walsh ξ x * walsh ξ x = 1 := by
      have sq (a : K) : sign a * sign a = 1 := by unfold sign; split <;> norm_num
      simp only [walsh,← prod_mul_distrib,sq,prod_const_one]
    simp [same]
  rw [if_neg e]
  obtain ⟨i,hi⟩ := Function.ne_iff.mp e
  have ex : ∃ v b, read b (x i v) ≠ read b (y i v) := by
    apply Classical.byContradiction
    intro no
    push_neg at no
    apply hi
    exact LinearMap.ext fun v => Prod.ext (no v true) (no v false)
  obtain ⟨v,b,hb⟩ := ex
  let η : Freq t E := fun j l => if j = i ∧ l = b then v else 0
  have value (a : Input t E) : walsh η a = sign (read b (a i v)) := by
    unfold walsh
    rw [prod_eq_single i,prod_eq_single b]
    · simp [η]
    · intro l _ ne; simp [η,ne,read,sign]
    · simp
    · intro j _ ne; simp [η,ne,read,sign]
    simp
  have neg : walsh η x * walsh η y = -1 := by
    rw [value,value,← sign_add]
    have n : ∀ a b : K, a ≠ b → a+b ≠ 0 := by decide
    simp [sign,n _ _ hb]
  have perm := Equiv.sum_comp (Equiv.addRight η) (fun ξ => walsh ξ x * walsh ξ y)
  have step (ξ : Freq t E) :
      walsh (ξ+η) x * walsh (ξ+η) y = -(walsh ξ x * walsh ξ y) := by
    rw [freq_add,freq_add,mul_mul_mul_comm,neg,mul_neg_one]
  simp only [Equiv.coe_addRight,step,sum_neg_distrib] at perm
  linarith

theorem walsh_iso (t : ℕ) (E : Type) [AddCommGroup E] [Module K E] [Finite E] :
    Isometry (walsh (t := t) (E := E)) (Fintype.card (Freq t E)) := by
  intro f
  have expand (u : Input t E → ℝ) :
      cf u f ^ 2 = ∑ x, ∑ y, (u x * u y) * (f x * f y) := by
    simp only [cf,pow_two,sum_mul,mul_sum]
    exact sum_congr rfl fun x _ => sum_congr rfl fun y _ => by ring
  simp_rw [expand]
  rw [sum_comm,energy,mul_sum]
  apply sum_congr rfl
  intro x _
  rw [sum_comm]
  simp only [← sum_mul,delta,ite_mul,zero_mul]
  simp [pow_two,mul_assoc]

variable {ξ : Freq t E} {P : Cuts t E} {S : Submodule K E} {T : Finset (Fin t)}

omit [Finite E] in
theorem seen_reads (h : Seen P S T ξ) : Reads (data P S T) (walsh ξ) := by
  intro x y eq
  apply prod_congr rfl
  intro i _
  apply prod_congr rfl
  intro b _
  have live : i ∈ T ∨ ξ i b ∈ S.map (P i) := or_iff_not_imp_left.mpr fun ne => h i ne b
  have e := congrFun (congrFun eq i) (ξ i b)
  simp only [data,if_pos live] at e
  rw [e]

theorem support_cf {f : Input t E → ℝ} (h : Reads (data P S T) f)
    (nz : cf (walsh ξ) f ≠ 0) : Seen P S T ξ := by
  intro i hi b
  by_contra no
  obtain ⟨l,notzero,kills⟩ :=
    Submodule.exists_dual_map_eq_bot_of_nmem no inferInstance
  let c : Pair := if b then (1,0) else (0,1)
  let y : Input t E := fun j => if j = i then l.smulRight c else 0
  have stable (x : Input t E) : f (x+y) = f x := by
    apply h
    funext j v
    by_cases e : j = i
    · subst j
      by_cases a : v ∈ S.map (P i)
      · have z : l v = 0 := by
          have mem : l v ∈ (S.map (P i)).map l := ⟨v,a,rfl⟩
          rw [kills] at mem
          exact mem
        simp [data,y,z]
      simp [data,hi,a]
    simp [data,y,e]
  have neg : walsh ξ y = -1 := by
    rw [walsh,prod_eq_single i]
    · cases b <;> simp [Fintype.prod_bool,y,read,c,sign,notzero]
    · intro j _ ne; simp [y,ne,read,sign]
    simp
  have perm := Equiv.sum_comp (Equiv.addRight y) (fun x => walsh ξ x * f x)
  simp only [Equiv.coe_addRight,row_add,neg,stable,mul_neg_one,neg_mul,sum_neg_distrib] at perm
  apply nz
  unfold cf
  linarith

#print axioms Mobile.walsh_iso
#print axioms Mobile.support_cf
end
end Mobile
