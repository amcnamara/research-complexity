import Lift
import Restriction

/-! A half-free restriction on which a rule may be first can be encoded
by pinning its tested bits, plus a copy of their original statuses.
This is a slack version of the Lovett–Wu–Zhang / Rossman encoding. -/
namespace Localize
open Finset

variable {I M : Type} [Fintype I] [Fintype M] [DecidableEq I] [DecidableEq M]

abbrev Code (I M : Type) := Restr (I × M)

def flat : Table I M ≃ Word (I × M) := (Equiv.curry I M Bool).symm

noncomputable def useful (A : Finset (Table I M)) := hit univ (A.image flat)

lemma mem_useful {A : Finset (Table I M)} {ρ : Code I M} :
    ρ ∈ useful A ↔ ∃ y ∈ A, ∀ p : I × M, Allows (ρ p) (y p.1 p.2) := by
  rw [useful,mem_hit]
  constructor
  · rintro ⟨_,hx,c⟩
    obtain ⟨y,hy,rfl⟩ := mem_image.mp hx
    exact ⟨y,hy,fun p => by simpa [flat] using c p⟩
  · rintro ⟨y,hy,c⟩
    exact ⟨flat y,mem_image_of_mem _ hy,fun p => by simpa [flat] using c p⟩

lemma usefulMass (A : Finset (Table I M)) : mass A ≤ mass (useful A)^2 := by
  apply le_trans _ (hitMass (A.image flat))
  unfold mass
  rw [card_image_of_injective _ flat.injective, Fintype.card_congr (flat (I := I) (M := M))]

def pin (J : Finset I) (x : Row I M) (a : Word I) (ρ : Code I M) : Code I M :=
  fun p => if p.1 ∈ J ∧ x p.1 = p.2 then (a p.1,a p.1) else ρ p

lemma pinMass (J : Finset I) (x : Row I M) (a : Word I) (H : Finset (Code I M)) :
    mass H ≤ mass (H.image (pin J x a)) * 4^J.card := by
  let P := H.image (pin J x a)
  let enc : ↥H → ↥P × (↥J → Cell) :=
    fun ρ => (⟨_,mem_image_of_mem (pin J x a) ρ.property⟩,fun i => ρ.val (i,x i))
  have inj : Function.Injective enc := by
    intro ρ σ eq
    apply Subtype.ext
    funext p
    by_cases hp : p.1 ∈ J ∧ x p.1 = p.2
    · have hh : ρ.val (p.1,x p.1) = σ.val (p.1,x p.1) :=
        congrFun (congrArg Prod.snd eq) ⟨p.1,hp.1⟩
      simpa [hp.2] using hh
    · have hh : pin J x a ρ.val = pin J x a σ.val :=
        congrArg Subtype.val (congrArg Prod.fst eq)
      simpa [pin,hp] using congrFun hh p
  have hc := Fintype.card_le_of_injective enc inj
  rw [Fintype.card_prod,Fintype.card_coe,Fintype.card_coe,Fintype.card_fun,Fintype.card_coe] at hc
  have h4 : Fintype.card Cell = 4 := by decide
  rw [h4] at hc
  unfold mass
  rw [mul_right_comm]
  apply mul_le_mul_of_nonneg_right _ (inv_nonneg.mpr (Nat.cast_nonneg _))
  exact_mod_cast hc

variable {s t : ℕ}

lemma pinsDisjoint (C : Fin s → Finset (Table I M)) (J : Fin s → Finset I)
    (x : Fin s → Row I M) (a : Fin s → Word I)
    (spec : ∀ i y, y ∈ C i ↔ Agree (J i) (read (x i) y) (a i)) :
    (↑(univ : Finset (Fin s)) : Set (Fin s)).PairwiseDisjoint
      (fun i => (useful (first C i)).image (pin (J i) (x i) (a i))) := by
  let P := fun i => (useful (first C i)).image (pin (J i) (x i) (a i))
  have ext (i) (ρ) (hp : ρ ∈ P i) :
      ∃ y ∈ first C i, ∀ p : I × M, Allows (ρ p) (y p.1 p.2) := by
    obtain ⟨σ,hs,rfl⟩ := mem_image.mp hp
    obtain ⟨y,hy,c⟩ := mem_useful.mp hs
    refine ⟨y,hy,?_⟩
    rintro ⟨j,b⟩
    by_cases h : j ∈ J i ∧ x i j = b
    · obtain ⟨hj,rfl⟩ := h
      have eq := (spec i y).mp (mem_filter.mp hy).1 j hj
      left
      simp [pin,hj]
      exact eq.symm
    · simpa [pin,h] using c (j,b)
  have order (i j) (ρ) (hi : ρ ∈ P i) (hj : ρ ∈ P j) : i ≤ j := by
    obtain ⟨y,hy,c⟩ := ext i ρ hi
    apply (mem_filter.mp hy).2
    apply (spec j y).mpr
    intro k hk
    obtain ⟨σ,_,eq⟩ := mem_image.mp hj
    have test := c (k,x j k)
    rw [← eq] at test
    have answer : a j k = y k (x j k) := by simpa [Allows,pin,hk] using test
    exact answer.symm
  intro i _ j _ ne
  exact disjoint_left.mpr (fun {ρ} hi hj => ne (le_antisymm (order i j ρ hi hj) (order j i ρ hj hi)))

/-- Standalone first-hit moment law for the Index cylinders, including
duplicate and unreachable rules, with no dependence on list length. -/
theorem indexMoment : Moment (Cylinder (I := I) (M := M) t) t := by
  classical
  intro s C small
  unfold Cylinder at small
  choose J x a k spec using small
  let H := fun i => useful (first C i)
  let P := fun i => (H i).image (pin (J i) (x i) (a i))
  have disj : (↑(univ : Finset (Fin s)) : Set (Fin s)).PairwiseDisjoint P :=
    pinsDisjoint C J x a spec
  have packed : ∑ i, mass (P i) ≤ 1 := by
    have eq : ∑ i, mass (P i) = mass (univ.biUnion P) := by
      unfold mass
      rw [card_biUnion disj,Nat.cast_sum,sum_mul]
    rw [eq]
    exact (mono (subset_univ _)).trans_eq one
  refine ⟨fun i => mass (H i), fun i => nonneg _,?_,?_⟩
  · intro i
    have q := nonneg (H i)
    have smallq := (mono (subset_univ (H i))).trans_eq one
    apply le_trans (pow_le_pow_left₀ (nonneg _) (usefulMass (first C i)) 2)
    rw [← pow_mul,show 2*2 = 3+1 from rfl,pow_succ]
    exact mul_le_of_le_one_right (pow_nonneg q _) smallq
  · calc
      _ ≤ ∑ i, mass (P i) * 4^t := by
        apply sum_le_sum
        intro i _
        exact (pinMass (J i) (x i) (a i) (H i)).trans (mul_le_mul_of_nonneg_left
          (pow_le_pow_right₀ (by norm_num) (k i).le) (nonneg _))
      _ ≤ 1 * 4^t := by
        rw [← sum_mul]
        exact mul_le_mul_of_nonneg_right packed (by positivity)
      _ ≤ 8^t := by
        rw [one_mul]
        exact pow_le_pow_left₀ (by norm_num) (by norm_num) t

/-- The only external combinatorial input remaining is FullRange. -/
theorem rectangle {O : Type} [Nonempty M] {D d : ℕ} {r : ℚ} {S : Word I → O → Prop}
    (G : Graph M S D) (hard : ¬ Fits S t ∅ (fun _ => false)) (pos : 0 < t)
    (hr : 0 ≤ r) (room : 2*r ≤ Fintype.card M)
    (price : 4 * 2^d * r^t ≤ (Fintype.card M : ℚ)^t)
    (range : FullRange I M r (cutoff d t)) : 2^d < D :=
  lift G hard pos hr room price range indexMoment

#print axioms indexMoment
#print axioms rectangle
end Localize
