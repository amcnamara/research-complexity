import Names

/-! Give a raw probe both bits of a coefficient pair. Outside a Hamming
neighborhood, fewer than H-2 such probes in a row still leave a fresh
pair at the proposed answer. -/
namespace NameBits
open Module Finset Mobile
open scoped Classical
noncomputable section
attribute [local instance] Fintype.ofFinite
variable {t H r d : ℕ}

abbrev Index (t : ℕ) := Fin t × Fin 3
abbrev Cells (t : ℕ) := Fin t → Finset (Index t)
abbrev Blocks (t : ℕ) := Input t (Tag t)

def support (v : Tag t) : Finset (Index t) :=
  univ.filter fun j => v j.1 j.2 ≠ 0

def ball (t H : ℕ) : Finset (Tag t) := univ.filter fun v => (support v).card ≤ H

def near (S : Submodule K (Tag t)) (H : ℕ) (v : Tag t) :=
  ∃ u ∈ S, v-u ∈ ball t H

def coords (J : Finset (Index t)) : Submodule K (Tag t) where
  carrier := {v | ∀ j ∉ J, v j.1 j.2 = 0}
  zero_mem' := by simp
  add_mem' := by
    intro x y hx hy j hj
    simp [hx j hj,hy j hj]
  smul_mem' := by
    intro a x hx j hj
    simp [hx j hj]

def measured (S : Submodule K (Tag t)) (i : Fin t) (J : Finset (Index t)) :=
  S.map (eraseSite t i) ⊔ coords J

variable {S : Submodule K (Tag t)} {i : Fin t} {J : Finset (Index t)} {v : Tag t}

theorem hidden (small : J.card < H-2) (far : ¬ near S H v) :
    eraseSite t i v ∉ measured S i J := by
  intro h
  obtain ⟨a,ha,c,hc,eq⟩ := Submodule.mem_sup.mp h
  obtain ⟨u,hu,rfl⟩ := ha
  apply far
  refine ⟨u,hu,mem_filter.mpr ⟨mem_univ _,?_⟩⟩
  let block := ({i} : Finset (Fin t)) ×ˢ (univ : Finset (Fin 3))
  have incl : support (v-u) ⊆ J ∪ block := by
    rintro ⟨j,k⟩ mem
    by_cases e : j = i
    · simp [block,e]
    by_cases f : (j,k) ∈ J
    · exact mem_union_left _ f
    have z : c j k = 0 := hc (j,k) f
    have same := congrFun (congrFun eq j) k
    simp [eraseSite,e,z] at same
    exact ((mem_filter.mp mem).2 (by simp [same])).elim
  have num : block.card = 3 := by simp [block]
  exact (card_le_card incl).trans ((card_union_le _ _).trans (by omega))

def fixed (S : Submodule K (Tag t)) (T : Finset (Fin t)) (Q : Cells t)
    (A : Blocks t → Prop) :=
  ∀ y : Blocks t, (∀ i ∈ T, y i = 0) →
    (∀ i, ∀ z ∈ measured S i (Q i), y i z = 0) → ∀ x, A (x+y) ↔ A x

def light (T : Finset (Fin t)) (Q : Cells t) (H : ℕ) :=
  (T ∪ univ.filter fun i => H-2 ≤ (Q i).card)ᶜ

variable {T : Finset (Fin t)} {Q : Cells t} {A : Blocks t → Prop}

theorem enough (h : 3 ≤ H) (rows : T.card ≤ r) (probes : ∑ i, (Q i).card ≤ d) :
    t-r-d/(H-2) ≤ (light T Q H).card := by
  let U := univ.filter fun i => H-2 ≤ (Q i).card
  have b : U.card ≤ d/(H-2) := by
    apply (Nat.le_div_iff_mul_le (by omega : 0 < H-2)).mpr
    have bound := sum_le_sum (s := U) (f := fun _ => H-2) (g := fun i => (Q i).card)
      (fun i hi => (mem_filter.mp hi).2)
    rw [sum_const,smul_eq_mul] at bound
    exact bound.trans ((sum_le_sum_of_subset (subset_univ U)).trans probes)
  unfold light
  rw [card_compl,Fintype.card_fin]
  have cap := (card_union_le T U).trans (Nat.add_le_add rows b)
  change t-r-d/(H-2) ≤ t-(T ∪ U).card
  omega

theorem distant (h : 3 ≤ H) {ok : Rule t (Tag t)} (miss : ∀ v i, ∃ c, ¬ ok v i c)
    (stable : fixed S T Q A) (rows : T.card ≤ r) (probes : ∑ i, (Q i).card ≤ d)
    (far : ¬ near S H v) :
    mass (fun x => A x ∧ Valid (eraseSite t) ok x v) ≤
      (3/4)^(t-r-d/(H-2)) * mass A := by
  let G := light T Q H
  let val (x : Blocks t) (i : Fin t) := x i (eraseSite t i v)
  have shifts (i) (hi : i ∈ G) (c : Pair) : ∃ y, ∀ x,
      (A (x+y) ↔ A x) ∧ val (x+y) i = val x i + c ∧
        ∀ j ∈ G, j ≠ i → val (x+y) j = val x j := by
    simp only [G,light,mem_compl,mem_union,mem_filter,mem_univ,true_and,not_or,not_le] at hi
    have free := hidden (i := i) hi.2 far
    obtain ⟨l,nz,kills⟩ := Submodule.exists_dual_map_eq_bot_of_nmem free inferInstance
    have one : l (eraseSite t i v) = 1 := (show ∀ a : K, a ≠ 0 → a = 1 by decide) _ nz
    let y : Blocks t := fun j => if j = i then l.smulRight c else 0
    have rowzero (j) (hj : j ∈ T) : y j = 0 := by
      have ne : j ≠ i := fun e => hi.1 (e ▸ hj)
      simp [y,ne]
    have zero (j z) (hz : z ∈ measured S j (Q j)) : y j z = 0 := by
      by_cases e : j = i
      · subst j
        have z0 : l z = 0 := by
          have m : l z ∈ (measured S i (Q i)).map l := ⟨z,hz,rfl⟩
          rw [kills] at m
          exact m
        simp [y,z0]
      simp [y,e]
    refine ⟨y,fun x => ⟨stable y rowzero zero x,?_,?_⟩⟩
    · simp [val,y,one]
    intro j _ ne; simp [val,y,ne]
  have bound := independent A val (ok v) (miss v) G shifts
  refine le_trans (b := mass (fun x => A x ∧ ∀ i ∈ G, ok v i (val x i)))
    (mono fun _ a => ⟨a.1,fun i _ => a.2 i⟩) ?_
  exact bound.trans (mul_le_mul_of_nonneg_right
    (pow_le_pow_of_le_one (by norm_num) (by norm_num) (enough h rows probes)) (mass_nonneg A))

#print axioms NameBits.hidden
#print axioms NameBits.distant
end
end NameBits
