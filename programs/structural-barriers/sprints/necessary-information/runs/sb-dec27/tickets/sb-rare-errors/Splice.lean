import Typical

/-! A sound prefix crossing forces ones throughout a group, even if
some members do not themselves accept. Use all possible unions of groups
to control fresh acceptances at gates with many touched positions. -/

namespace SoundScan
open PartialRead FullRead Finset
open scoped Classical
noncomputable section

variable {n s L : ℕ} {V : Type} (P : Paths n L s (Addr n) V)

def arrive (x : Table n) (i : Addr n) (v : V) : Prop :=
  P.rank v < L ∧ P.rank v ∉ P.H x i ∧ P.visit x i (P.rank v) = v

lemma preserves {x y : Table n} {i : Addr n} {v : V} (h : arrive P x i v)
    (same : ∀ j ∈ P.read v, x j = y j) : arrive P y i v := by
  obtain ⟨here,holes,_⟩ := P.prior x y i _ h.1 h.2.1 (by rw [h.2.2]; exact same)
  exact ⟨h.1,(holes _ le_rfl).not.mpr h.2.1,here.trans h.2.2⟩

def fresh (x : Table n) (i : Addr n) (v : V) := arrive P x i v ∧ i ∉ P.read v

/-- Additional inputs from one sound graph. The past at a specific
arrival uses actual wires. The splice runs the suffix of i from v after
the prefix of j. The shared input table is unchanged. -/
structure Sound where
  U : V → Finset (Fin n)
  past : Table n → Addr n → V → Finset (Wire n)
  touched : ∀ x j v, arrive P x j v → ∀ k ∈ U v, ∃ d, Sum.inl (d,k) ∈ past x j v
  twice : ∀ x i t, t ∉ P.H x i → t < L →
    ((P.A x i).filter (· < t)).card ≤ 2*(U (P.visit x i t)).card
  live : ∀ x i, P.answer x i = true → P.live x i
  trueBit : ∀ x i, P.answer x i = true → x i = true
  splice : ∀ x i j v, arrive P x i v → arrive P x j v → P.answer x i = true →
    task (mix (past x j v) (diag j x) (diag i x)) = true

def tag (U : Finset (Fin n)) (i : Addr n) := fun k : ↥(Uᶜ : Finset (Fin n)) => i k

variable {P} (G : Sound P)

theorem forced {x : Table n} {i j : Addr n} {v : V}
    (hi : arrive P x i v) (hj : arrive P x j v) (yes : P.answer x i = true)
    (same : tag (G.U v) i = tag (G.U v) j) : x j = true := by
  let z := mix (G.past x j v) (diag j x) (diag i x)
  have hit : task z = true := G.splice _ _ _ _ hi hj yes
  unfold task at hit
  split at hit
  · rename_i agree
    have id : row z true = j := by
      funext k
      by_cases h : k ∈ G.U v
      · obtain ⟨d,seen⟩ := G.touched _ _ _ hj k h
        have eq : row z true = row z d := by cases d; exact agree.symm; rfl
        rw [eq]
        simp [row,z,mix,FullRead.diag,seen]
      have eq : i k = j k := congrFun same ⟨k,mem_compl.mpr h⟩
      simp [row,z,mix,FullRead.diag,eq]
    rw [id] at hit
    simpa [z,mix,FullRead.diag] using hit
  contradiction

def group (v : V) (S : Finset (↥((G.U v)ᶜ : Finset (Fin n)) → Bool)) :
    Assertion (Addr n) where
  mask := (P.read v)ᶜ
  cells := fun x => univ.filter fun i => fresh P x i v ∧ tag (G.U v) i ∈ S
  inside := fun _ _ hi => mem_compl.mpr (mem_filter.mp hi).2.1.2
  stable := by
    intro x y eq
    have out : ∀ j ∈ P.read v, x j = y j :=
      fun j hj => eq j (fun ne => (mem_compl.mp ne) hj)
    ext i
    simp only [mem_filter,mem_univ,true_and,fresh]
    have h : arrive P x i v ↔ arrive P y i v :=
      ⟨fun a => preserves P a out,fun b => preserves P b (fun j hj => (out j hj).symm)⟩
    rw [h]

def menu (m : ℕ) (v : V) :=
  if m ≤ (G.U v).card then univ.image (group G v) else ∅

def direct (m : ℕ) (x : Table n) (v : V) :=
  if m ≤ (G.U v).card then
    univ.filter (fun i => fresh P x i v ∧ P.answer x i = true) else ∅

variable [Fintype V]

def allGroups (m : ℕ) := univ.biUnion (menu G m)

theorem group_count (m : ℕ) :
    (allGroups G m).card ≤ Fintype.card V * 2^(2^(n-m)) := by
  apply le_trans card_biUnion_le
  rw [← card_univ (α := V),← Nat.cast_id (card univ),← nsmul_eq_mul]
  apply sum_le_card_nsmul
  intro v _
  unfold menu
  split
  · rename_i le
    refine card_image_le.trans ?_
    rw [card_univ,Fintype.card_finset,Fintype.card_fun,Fintype.card_coe,
      card_compl,Fintype.card_fin,Fintype.card_bool]
    exact Nat.pow_le_pow_right (by decide) (Nat.pow_le_pow_right (by decide) (by omega))
  exact Nat.zero_le _

theorem capacity (m : ℕ) (x : Table n)
    (ok : x ∉ failures (allGroups G m) (2^(n-m)) n) (v : V) :
    (direct G m x v).card < 2^(n-m) + 6*n := by
  unfold direct
  split
  · rename_i high
    let D := univ.filter (fun i => fresh P x i v ∧ P.answer x i = true)
    let S := D.image (tag (G.U v))
    have sub : D ⊆ (group G v S).cells x := fun i hi =>
      mem_filter.mpr ⟨mem_univ _,(mem_filter.mp hi).2.1,mem_image_of_mem _ hi⟩
    refine lt_of_le_of_lt (card_le_card sub) (Assertion.safe _ ok ?_ ?_)
    · refine mem_biUnion.mpr ⟨v,mem_univ _,?_⟩
      rw [menu,if_pos high]
      exact mem_image_of_mem _ (mem_univ S)
    intro j hj
    obtain ⟨seen,val⟩ := (mem_filter.mp hj).2
    obtain ⟨i,hi,eq⟩ := mem_image.mp val
    obtain ⟨a,b⟩ := (mem_filter.mp hi).2
    exact forced G a.1 seen.1 b eq
  exact Nat.add_pos_left (Nat.two_pow_pos _) _

#print axioms forced
#print axioms capacity
end
end SoundScan
