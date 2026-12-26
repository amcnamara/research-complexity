import Defect

/-! A decoder prefix is invariant under independent changes of the
unobserved directions in unread rows. The rule may depend on the
initial residual and the label, which stay fixed. -/
namespace NameBits
open Module Finset Mobile
open scoped Classical
noncomputable section
attribute [local instance] Fintype.ofFinite
variable {t r h : ℕ} {E : Type} [AddCommGroup E] [Module K E] [Finite E]
variable {P : Cuts t E} {ok : Rule t E}

def mass {X : Type} [Fintype X] (A : X → Prop) := ∑ x, bit (A x)

theorem mass_nonneg {X : Type} [Fintype X] (A : X → Prop) : 0 ≤ mass A :=
  sum_nonneg fun _ _ => bit_nonneg _

theorem mono {X : Type} [Fintype X] {A B : X → Prop} (f : ∀ x, A x → B x) :
    mass A ≤ mass B := by
  apply sum_le_sum
  intro x _
  by_cases a : A x
  · simp [bit,a,f x a]
  exact le_trans (show bit (A x) ≤ 0 by simp [bit,a]) (bit_nonneg _)

def Stable (P : Cuts t E) (S : Submodule K E) (T : Finset (Fin t)) (A : Input t E → Prop) :=
  ∀ y : Input t E, (∀ i ∈ T, y i = 0) → (∀ i, ∀ z ∈ S, y i (P i z) = 0) →
    ∀ x, A (x+y) ↔ A x

def enlarge (S : Submodule K E) (v : E) := S ⊔ Submodule.span K {v}

theorem dim_le (S : Submodule K E) (v : E) :
    finrank K (enlarge S v) ≤ finrank K S + 1 := by
  have e : finrank K (Submodule.span K {v}) ≤ 1 := by
    simpa using (finrank_span_finset_le_card (R := K) ({v} : Finset E))
  have eq := Submodule.finrank_sup_add_finrank_inf_eq S (Submodule.span K {v})
  unfold enlarge
  omega

variable {S : Submodule K E} {T : Finset (Fin t)} {A : Input t E → Prop}

/-- One chosen candidate outside the old span. -/
theorem fresh (sep : Separate P) (miss : ∀ v i, ∃ c, ¬ ok v i c)
    (stable : Stable P S T A) (rows : T.card ≤ r) (dim : finrank K S ≤ h)
    {v : E} (outside : v ∉ S) :
    mass (fun x => A x ∧ Valid P ok x v) ≤ (3/4)^(t-r-h-1) * mass A := by
  let U := enlarge S v
  let G := clearRows P U T
  have n : t-r-h-1 ≤ G.card := by
    unfold G clearRows
    rw [card_compl,Fintype.card_fin]
    have := (card_union_le T (lost P U)).trans
      (Nat.add_le_add rows ((lost_le sep U).trans (dim_le S v)))
    omega
  let value (x : Input t E) (i : Fin t) := x i (P i v)
  have shifts (i) (hi : i ∈ G) (c : Pair) : ∃ y, ∀ x,
      (A (x+y) ↔ A x) ∧ value (x+y) i = value x i + c ∧
        ∀ j ∈ G, j ≠ i → value (x+y) j = value x j := by
    simp only [G,clearRows,mem_compl,mem_union,not_or] at hi
    have free : P i v ∉ S.map (P i) := by
      rintro ⟨z,hz,e⟩
      have hz' : z ∈ U := (le_sup_left : S ≤ U) hz
      have hv : v ∈ U := (le_sup_right : Submodule.span K {v} ≤ U)
        (Submodule.mem_span_singleton_self v)
      have eq : (⟨z,hz'⟩ : U) = ⟨v,hv⟩ := intact hi.2 e
      have same : z = v := congrArg Subtype.val eq
      exact outside (same ▸ hz)
    obtain ⟨l,nz,kills⟩ := Submodule.exists_dual_map_eq_bot_of_nmem free inferInstance
    have one : l (P i v) = 1 := (show ∀ a : K, a ≠ 0 → a = 1 by decide) _ nz
    let y : Input t E := fun j => if j = i then l.smulRight c else 0
    have rows' (j) (hj : j ∈ T) : y j = 0 := by
      have ne : j ≠ i := fun e => hi.1 (e ▸ hj)
      simp [y,ne]
    have fixes (j z) (hz : z ∈ S) : y j (P j z) = 0 := by
      by_cases e : j = i
      · subst j
        have zero : l (P i z) = 0 := by
          have m : l (P i z) ∈ (S.map (P i)).map l := ⟨_,⟨z,hz,rfl⟩,rfl⟩
          rw [kills] at m
          exact m
        simp [y,zero]
      simp [y,e]
    refine ⟨y,fun x => ⟨stable y rows' fixes x,?_,?_⟩⟩
    · simp [value,y,one]
    intro j _ ne
    simp [value,y,ne]
  have bound := independent A value (ok v) (miss v) G shifts
  refine le_trans (b := mass (fun x => A x ∧ ∀ i ∈ G, ok v i (value x i)))
    (mono fun _ a => ⟨a.1,fun i _ => a.2 i⟩) ?_
  exact bound.trans (mul_le_mul_of_nonneg_right
    (pow_le_pow_of_le_one (by norm_num) (by norm_num) n) (mass_nonneg A))

#print axioms NameBits.fresh
end
end NameBits
