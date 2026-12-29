import Order

/- Order supplies ordinary finite tuples, their first-letter fibres and
   disjoint packing. A tree here has a *variable* branching threshold.
   Its elements are actual lifts, one per selected word. -/
namespace Branch

open OrderCut Finset

variable {X : Type} [Fintype X] [DecidableEq X] {p : ℕ}

inductive Trace (b : ℕ) : {p : ℕ} → Finset (Word X p) →
    Word Bool p → Finset (Word X p) → Prop
  | empty {p} (C : Finset (Word X p)) (m) : Trace b C m ∅
  | base (C : Finset (Word X 0)) (m) : Trace b C m C
  | skip {p} {C : Finset (Word X (p+1))} {x m D} (t : Trace b (fibre C x) m D) :
      Trace b C (put false m) (D.image (put x))
  | take {p} {C : Finset (Word X (p+1))} {m} {D : X → Finset (Word X p)}
      (t : ∀ x, Trace b (fibre C x) m (D x))
      (wide : b < (univ.filter fun x => (D x).Nonempty).card) :
      Trace b C (put true m) (pack D)

variable (b : ℕ)

def missed : {p : ℕ} → Word Bool p → ℕ
  | 0, _ => 0
  | _+1, m => if m 0 then missed (Fin.tail m) else missed (Fin.tail m) + 1

open Classical in
noncomputable def leaves (C : Finset (Word X p)) (m : Word Bool p) :=
  (univ.filter fun D => Trace b C m D).sup Finset.card

lemma attains (C : Finset (Word X p)) (m : Word Bool p) :
    ∃ D, Trace b C m D ∧ D.card = leaves b C m := by
  classical
  let U := univ.filter fun D => Trace b C m D
  have h : ∅ ∈ U := mem_filter.mpr ⟨mem_univ _,Trace.empty _ _⟩
  obtain ⟨D,mem,ge⟩ := exists_max_image U Finset.card ⟨_,h⟩
  exact ⟨D,(mem_filter.mp mem).2, le_antisymm
    (le_sup (f := Finset.card) mem) (Finset.sup_le ge)⟩

lemma bound {C D : Finset (Word X p)} {m} (h : Trace b C m D) :
    D.card ≤ leaves b C m := by
  classical
  exact le_sup (f := Finset.card) (mem_filter.mpr ⟨mem_univ _,h⟩)

lemma split (C : Finset (Word X (p+1))) (m : Word Bool p) :
    ∑ x, leaves b (fibre C x) m ≤ leaves b C (put true m) +
      b * leaves b C (put false m) := by
  classical
  choose D ht hsize using fun x => attains b (fibre C x) m
  let U := univ.filter fun x => (D x).Nonempty
  simp_rw [← hsize]
  by_cases h : b < U.card
  · have e := bound b (Trace.take ht h)
    rw [size_pack] at e
    exact Nat.le_add_right_of_le e
  · have sk (x : X) : (D x).card ≤ leaves b C (put false m) := by
      simpa [card_image_of_injective _ (put_inj x)] using bound b (Trace.skip (ht x))
    have outside (x : X) (_ : x ∈ univ) (no : x ∉ U) : (D x).card = 0 := by
      simp [U,nonempty_iff_ne_empty] at no
      simp [no]
    rw [← sum_subset (subset_univ U) outside]
    rw [Nat.add_comm]
    apply Nat.le_add_right_of_le
    calc
      _ ≤ ∑ _x ∈ U, leaves b C (put false m) := sum_le_sum fun x _ => sk x
      _ = U.card * leaves b C (put false m) := by simp
      _ ≤ _ := Nat.mul_le_mul_right _ (Nat.le_of_not_lt h)

noncomputable def score (C : Finset (Word X p)) (m : Word Bool p) :=
  b^(missed m) * leaves b C m

lemma head_score (C : Finset (Word X (p+1))) (m : Word Bool p) :
    ∑ x, score b (fibre C x) m ≤ score b C (put true m) + score b C (put false m) := by
  simp only [score,← mul_sum,missed,put_zero,tail_put,if_true,Bool.false_eq_true,
    if_false,pow_succ,mul_assoc,← mul_add]
  exact Nat.mul_le_mul_left _ (split b C m)

lemma mass_bound (C : Finset (Word X p)) : C.card ≤ ∑ m, score b C m := by
  induction p with
  | zero =>
    let m : Word Bool 0 := fun _ => false
    have h : C.card ≤ score b C m := by
      simpa [score,missed] using bound b (Trace.base C m)
    exact h.trans (single_le_sum (f := score b C) (fun _ _ => Nat.zero_le _) (mem_univ _))
  | succ p ih =>
    calc
      _ = ∑ x, (fibre C x).card := by rw [← size_pack, rebuild]
      _ ≤ ∑ x, ∑ m, score b (fibre C x) m := sum_le_sum fun x _ => ih _
      _ = ∑ m, ∑ x, score b (fibre C x) m := sum_comm
      _ ≤ ∑ m, (score b C (put true m) + score b C (put false m)) :=
        sum_le_sum fun m _ => head_score b C m
      _ = _ := by
        let e : Bool × Word Bool p ≃ Word Bool (p+1) := Fin.consEquiv (fun _ => Bool)
        rw [← Equiv.sum_comp e (score b C), Fintype.sum_prod_type, Fintype.sum_bool,
          sum_add_distrib]
        rfl

theorem project (C : Finset (Word X p)) :
    ∃ m D, Trace b C m D ∧ C.card ≤ 2^p * (b^(missed m) * D.card) := by
  classical
  obtain ⟨m,_,h⟩ := exists_max_image univ (score b C) univ_nonempty
  obtain ⟨D,t,r⟩ := attains b C m
  refine ⟨m,D,t,?_⟩
  rw [r]
  calc
    _ ≤ ∑ j, score b C j := mass_bound b C
    _ ≤ ∑ _j : Word Bool p, score b C m := sum_le_sum h
    _ = _ := by simp [Word,score,Fintype.card_fun]

variable {Y : Type} [DecidableEq Y]

lemma contained {C D : Finset (Word X p)} {m} (h : Trace b C m D) : D ⊆ C := by
  induction h with
  | empty => exact empty_subset _
  | base => exact Subset.rfl
  | skip _ ih =>
    intro v hv
    obtain ⟨u,hu,rfl⟩ := mem_image.mp hv
    exact mem_fibre.mp (ih hu)
  | take _ _ ih =>
    intro v hv
    obtain ⟨x,u,hu,rfl⟩ := mem_pack.mp hv
    exact mem_fibre.mp (ih x hu)

/-- Retain the first k positions of a lift. Force the guard to differ
    from the fixed guide at every later selected coordinate. -/
theorem reroute (marker : X → Y)
    (small : ∀ y, (univ.filter fun x => marker x = y).card ≤ b)
    {C D : Finset (Word X p)} {m} (h : Trace b C m D)
    (guide : Word Y p) (k : ℕ) (v : Word X p) (hv : v ∈ D) :
    ∃ z ∈ D, (∀ i : Fin p, i.val < k → z i = v i) ∧
      (∀ i : Fin p, k ≤ i.val → m i = true → marker (z i) ≠ guide i) := by
  induction h generalizing k with
  | empty => simp at hv
  | base => exact ⟨v,hv,fun i => Fin.elim0 i, fun i => Fin.elim0 i⟩
  | @skip p C x m D _ ih =>
    obtain ⟨w,hw,rfl⟩ := mem_image.mp hv
    obtain ⟨z,hz,same,diff⟩ := ih (Fin.tail guide) (k-1) w hw
    refine ⟨put x z,mem_image_of_mem _ hz,?_,?_⟩
    · intro i h
      cases i using Fin.cases with
      | zero => rfl
      | succ i => simpa using same i (by simp at h; omega)
    · intro i h he
      cases i using Fin.cases with
      | zero => simp at he
      | succ i => simpa [Fin.tail] using diff i (by simp at h; omega) (by simpa using he)
  | @take p C m D _ wide ih =>
    obtain ⟨x,w,hw,rfl⟩ := mem_pack.mp hv
    cases k with
    | zero =>
      have outside : ¬(univ.filter fun y => (D y).Nonempty) ⊆
          univ.filter fun y => marker y = guide 0 := by
        intro inc
        exact (not_le.mpr wide) ((card_le_card inc).trans (small _))
      obtain ⟨y,hy,hn⟩ := not_subset.mp outside
      obtain ⟨u,hu⟩ := (mem_filter.mp hy).2
      obtain ⟨z,hz,_,diff⟩ := ih y (Fin.tail guide) 0 u hu
      refine ⟨put y z,mem_pack.mpr ⟨y,z,hz,rfl⟩,by simp,?_⟩
      intro i _ he
      cases i using Fin.cases with
      | zero => simpa using hn
      | succ i => simpa [Fin.tail] using diff i (Nat.zero_le _) (by simpa using he)
    | succ k =>
      obtain ⟨z,hz,same,diff⟩ := ih x (Fin.tail guide) k w hw
      refine ⟨put x z,mem_pack.mpr ⟨x,z,hz,rfl⟩,?_,?_⟩
      · intro i h
        cases i using Fin.cases with
        | zero => rfl
        | succ i => simpa using same i (by simpa using h)
      · intro i h he
        cases i using Fin.cases with
        | zero => simp at h
        | succ i => simpa [Fin.tail] using diff i (by simpa using h) (by simpa using he)

#print axioms contained
#print axioms reroute
#print axioms split
#print axioms mass_bound
#print axioms project
end Branch
