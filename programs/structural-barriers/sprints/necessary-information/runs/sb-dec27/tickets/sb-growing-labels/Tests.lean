import Mathlib.Data.List.Pairwise

/-! Separate positive and negative constant tests by one tree of bounded depth.
    A set is represented by a column of the relation E on labels. -/

namespace Growing

inductive Tree (L : Type) where
  | leaf : Bool → Tree L
  | branch : L → Tree L → Tree L → Tree L

variable {L Z : Type}

def Tree.run (t : L → Bool) : Tree L → Bool
  | .leaf a => a
  | .branch l left right => if t l then right.run t else left.run t

def Tree.depth : Tree L → ℕ
  | .leaf _ => 0
  | .branch _ left right => max left.depth right.depth + 1

def Bound (E : L → Z → Prop) (C : Z → Prop) (n : ℕ) : Prop :=
  ∀ w : List (L × Z), (∀ p ∈ w, C p.2 ∧ E p.1 p.2) →
    w.Pairwise (fun p q => ¬ E p.1 q.2) → w.length ≤ n

variable {E : L → Z → Prop} {S T : Z → Prop} {a b : ℕ}

theorem smaller (h : Bound E S a) {z : Z} {l : L} (hz : S z) (hl : E l z) :
    1 ≤ a ∧ Bound E (fun u => S u ∧ ¬ E l u) (a-1) := by
  have prefixBound : ∀ w : List (L × Z), (∀ p ∈ w, (S p.2 ∧ ¬ E l p.2) ∧ E p.1 p.2) →
      w.Pairwise (fun p q => ¬ E p.1 q.2) → w.length + 1 ≤ a := by
    intro w hit pw
    apply h ((l,z) :: w)
    · intro p hp
      rcases List.mem_cons.mp hp with rfl | hmem
      · exact ⟨hz, hl⟩
      · exact ⟨(hit p hmem).1.1, (hit p hmem).2⟩
    · exact List.pairwise_cons.mpr ⟨fun p hp => (hit p hp).1.2, pw⟩
  refine ⟨prefixBound [] (by simp) (by simp), ?_⟩
  intro w hit pw
  have := prefixBound w hit pw
  omega

def Separates (E : L → Z → Prop) (S T : Z → Prop) (d : Tree L) : Prop :=
  ∀ t : L → Bool,
    (∀ z, S z → (∀ l, E l z → t l = true) → d.run t = true) ∧
    (∀ z, T z → (∀ l, E l z → t l = false) → d.run t = false)

theorem build {S T : Z → Prop} {a b : ℕ} (ha : Bound E S a) (hb : Bound E T b)
    (cross : ∀ z w, S z → T w → ∃ l, E l z ∧ E l w) :
    ∃ d : Tree L, d.depth ≤ a + b ∧ Separates E S T d := by
  classical
  by_cases lsome : ∃ z, S z
  · by_cases rsome : ∃ w, T w
    · obtain ⟨z, hz⟩ := lsome
      obtain ⟨w, hw⟩ := rsome
      obtain ⟨l, hl, hr⟩ := cross z w hz hw
      obtain ⟨pa, sa⟩ := smaller ha hz hl
      obtain ⟨pb, sb⟩ := smaller hb hw hr
      obtain ⟨dl, bl, sl⟩ := build sa hb (fun u v hu hv => cross u v hu.1 hv)
      obtain ⟨dr, br, sr⟩ := build ha sb (fun u v hu hv => cross u v hu hv.1)
      refine ⟨.branch l dl dr, ?_, ?_⟩
      · simp only [Tree.depth]
        omega
      · intro t
        constructor
        · intro u hu hit
          cases e : t l
          · have miss : ¬ E l u := fun h => Bool.false_ne_true (e.symm.trans (hit l h))
            simpa only [Tree.run, e, Bool.false_eq_true, if_false] using
              (sl t).1 u ⟨hu, miss⟩ hit
          · simpa only [Tree.run, e, if_true] using (sr t).1 u hu hit
        · intro u hu hit
          cases e : t l
          · simpa only [Tree.run, e, Bool.false_eq_true, if_false] using (sl t).2 u hu hit
          · have miss : ¬ E l u := fun h => Bool.false_ne_true ((hit l h).symm.trans e)
            simpa only [Tree.run, e, if_true] using (sr t).2 u ⟨hu, miss⟩ hit
    · refine ⟨.leaf true, Nat.zero_le _, fun _ => ⟨fun _ _ _ => rfl, ?_⟩⟩
      exact fun w hw _ => (rsome ⟨w,hw⟩).elim
  · refine ⟨.leaf false, Nat.zero_le _, fun _ => ⟨?_, fun _ _ _ => rfl⟩⟩
    exact fun z hz _ => (lsome ⟨z,hz⟩).elim
termination_by a + b
decreasing_by all_goals omega

theorem one_color (h : Bound E S a)
    (shared : ∀ u v, S u → S v → ∃ l, E l u ∧ E l v) :
    ∃ d : Tree L, d.depth ≤ 2*a ∧
      ∀ (t : L → Bool) (z : Z) (bit : Bool), S z → (∀ l, E l z → t l = bit) →
        d.run t = bit := by
  obtain ⟨d, bd, ok⟩ := build h h shared
  refine ⟨d, by omega, ?_⟩
  intro t z bit hz he
  cases bit
  · exact (ok t).2 z hz he
  · exact (ok t).1 z hz he

#print axioms build
#print axioms one_color

end Growing
