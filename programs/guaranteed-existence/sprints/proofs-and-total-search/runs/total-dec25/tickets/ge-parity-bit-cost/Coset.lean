import Fresh

/-! Charge a new affine coset once, at the prefix before the reply.
Subsequent row and residual branches are partitions of their parent. -/
namespace NameBits
open Module Finset Mobile
open scoped Classical
noncomputable section
attribute [local instance] Fintype.ofFinite
variable {X I : Type} [Fintype X] [Fintype I]

theorem mass_union {B : X → Prop} (A : I → X → Prop)
    (cover : ∀ x, B x → ∃ i, A i x) : mass B ≤ ∑ i, mass (A i) := by
  unfold mass
  rw [sum_comm (s := (univ : Finset I))]
  apply sum_le_sum
  intro x _
  by_cases b : B x
  · obtain ⟨i,h⟩ := cover x b
    have one : bit (B x) = bit (A i x) := by simp [bit,b,h]
    rw [one]
    exact single_le_sum (f := fun j => bit (A j x)) (fun _ _ => bit_nonneg _) (mem_univ i)
  simp [bit,b]

theorem mass_two {A B C : X → Prop} (cover : ∀ x, A x → B x ∨ C x) :
    mass A ≤ mass B + mass C := by
  unfold mass
  rw [← sum_add_distrib]
  apply sum_le_sum
  intro x _
  by_cases a : A x
  · rcases cover x a with b | c
    · simp only [show bit (A x) = bit (B x) by simp [bit,a,b]]
      exact le_add_of_nonneg_right (bit_nonneg _)
    rw [show bit (A x) = bit (C x) by simp [bit,a,c]]
    exact le_add_of_nonneg_left (bit_nonneg _)
  exact (show bit (A x) ≤ 0 by simp [bit,a]).trans (add_nonneg (bit_nonneg _) (bit_nonneg _))

theorem partition_mass (A : X → Prop) (f : X → I) :
    (∑ i, mass (fun x => A x ∧ f x = i)) = mass A := by
  unfold mass
  rw [sum_comm]
  apply sum_congr rfl
  intro x _
  by_cases a : A x <;> simp [bit,a]

theorem partition_bound (A : X → Prop) (f : X → I) (B : I → X → Prop) (d : ℝ)
    (h : ∀ i, mass (fun x => (A x ∧ f x = i) ∧ B i x) ≤
      d * mass (fun x => A x ∧ f x = i)) :
    mass (fun x => A x ∧ B (f x) x) ≤ d * mass A := by
  have bound := sum_le_sum (s := univ) (fun i _ => h i)
  rw [← mul_sum,partition_mass A f] at bound
  exact (mass_union (fun i x => (A x ∧ f x = i) ∧ B i x)
    (fun x h => ⟨f x,⟨h.1,rfl⟩,h.2⟩)).trans bound

variable {t r h : ℕ} {E : Type} [AddCommGroup E] [Module K E] [Finite E]
variable {P : Cuts t E} {ok : Rule t E}
variable {S : Submodule K E} {T : Finset (Fin t)} {A : Input t E → Prop}

omit [Finite E] in
theorem in_coset {d v : E} (mem : d ∈ enlarge S v) (outside : d ∉ S) :
    ∃ z : S, d = z.val + v := by
  obtain ⟨u,hu,w,hw,eq⟩ := Submodule.mem_sup.mp mem
  obtain ⟨c,ec⟩ := Submodule.mem_span_singleton.mp hw
  have nz : c ≠ 0 := by
    intro e
    subst c
    simp at ec
    rw [← ec,add_zero] at eq
    exact outside (eq ▸ hu)
  have one : c = 1 := (show ∀ a : K, a ≠ 0 → a = 1 by decide) _ nz
  rw [one,one_smul] at ec
  exact ⟨⟨u,hu⟩,by rw [← eq,← ec]⟩

theorem new_coset (sep : Separate P) (miss : ∀ v i, ∃ c, ¬ ok v i c)
    (stable : Stable P S T A) (rows : T.card ≤ r) (dim : finrank K S ≤ h)
    (v : E) (d : Input t E → E) :
    mass (fun x => A x ∧ d x ∉ S ∧ d x ∈ enlarge S v ∧ Valid P ok x (d x)) ≤
      (2^h * (3/4)^(t-r-h-1)) * mass A := by
  let F (z : S) (x) := A x ∧ z.val + v ∉ S ∧ Valid P ok x (z.val+v)
  have each (z : S) : mass (F z) ≤ (3/4)^(t-r-h-1) * mass A := by
    by_cases e : z.val+v ∈ S
    · have zero : mass (F z) = 0 := by simp [F,e,mass,bit]
      rw [zero]
      exact mul_nonneg (by positivity) (mass_nonneg _)
    exact (mono fun _ a => ⟨a.1,a.2.2⟩).trans (fresh sep miss stable rows dim e)
  have bound := sum_le_card_nsmul (univ : Finset S) (fun z => mass (F z)) _
    (fun z _ => each z)
  rw [nsmul_eq_mul,card_univ,Module.card_eq_pow_finrank (K := K),
    show Fintype.card K = 2 by simp [K,ZMod.card],Nat.cast_pow,Nat.cast_ofNat] at bound
  refine le_trans (mass_union F ?_) (bound.trans ?_)
  · intro x hx
    obtain ⟨z,hz⟩ := in_coset hx.2.2.1 hx.2.1
    exact ⟨z,hx.1,hz ▸ hx.2.1,hz ▸ hx.2.2.2⟩
  rw [mul_assoc]
  exact mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num) dim)
    (mul_nonneg (by positivity) (mass_nonneg _))

#print axioms NameBits.new_coset
end
end NameBits
