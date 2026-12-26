import Std

/- A size test P b c n can include all targets of ordinary degree A,
   or just the nth target of one family. The only needed order law is
   that a smaller request c is easier. No effectiveness is assumed. -/
namespace NegationDegree

def Eventually (p : Nat → Prop) : Prop := ∃ N, ∀ n ≥ N, p n
def Grows (r : Nat → Nat) : Prop := ∀ c, Eventually (fun n => c ≤ r n)

abbrev Test := Nat → Nat → Nat → Prop

def Down (P : Test) : Prop :=
  ∀ b c d n, c ≤ d → P b d n → P b c n

def Common (P : Test) : Prop :=
  ∃ b, ∀ c, Eventually (P b c)

def Moving (P : Test) (cap : Nat → Nat) : Prop :=
  ∃ b r, Grows r ∧ (∀ n, r n ≤ cap n) ∧ Eventually (fun n => P b (r n) n)

def Obstruction (P : Test) : Prop :=
  ∀ b, ∃ c, ∀ N, ∃ n ≥ N, ¬ P b c n

private theorem best (p : Nat → Prop) (m : Nat) :
    ∃ r ≤ m, ∀ c ≤ m, p c → c ≤ r ∧ p r := by
  induction m with
  | zero =>
    exact ⟨0, Nat.le_refl _, fun c hc h => ⟨hc, Nat.eq_zero_of_le_zero hc ▸ h⟩⟩
  | succ m ih =>
    by_cases h : p (m+1)
    · exact ⟨m+1, Nat.le_refl _, fun _ hc _ => ⟨hc, h⟩⟩
    · obtain ⟨r, hr, hs⟩ := ih
      refine ⟨r, Nat.le_succ_of_le hr, ?_⟩
      intro c hc pc
      have ne : c ≠ m+1 := fun e => h (e ▸ pc)
      exact hs c (by omega) pc

theorem common_iff_moving {P : Test} {cap : Nat → Nat}
    (down : Down P) (grow : Grows cap) : Common P ↔ Moving P cap := by
  constructor
  · rintro ⟨b, hb⟩
    have pick := fun n => best (fun c => P b c n) (cap n)
    let r := fun n => Classical.choose (pick n)
    have spec (n) : r n ≤ cap n ∧ ∀ c ≤ cap n, P b c n → c ≤ r n ∧ P b (r n) n :=
      Classical.choose_spec (pick n)
    refine ⟨b, r, ?_, fun n => (spec n).1, ?_⟩
    · intro c
      obtain ⟨N, hN⟩ := hb c
      obtain ⟨M, hM⟩ := grow c
      exact ⟨max N M, fun n hn =>
        ((spec n).2 c (hM n (by omega)) (hN n (by omega))).1⟩
    · obtain ⟨N, hN⟩ := hb 0
      exact ⟨N, fun n hn => ((spec n).2 0 (Nat.zero_le _) (hN n hn)).2⟩
  · rintro ⟨b, r, hr, _, N, hN⟩
    refine ⟨b, fun c => ?_⟩
    obtain ⟨M, hM⟩ := hr c
    exact ⟨max N M, fun n hn =>
      down b c (r n) n (hM n (by omega)) (hN n (by omega))⟩

theorem obstruction_iff {P : Test} : Obstruction P ↔ ¬ Common P := by
  simp only [Obstruction, Common, Eventually, not_exists, not_imp, Classical.not_forall, exists_prop]

/-- An abstract countermodel to exchanging the degree and the request. -/
theorem fixed_only :
    let P : Test := fun b c _ => c ≤ b
    Down P ∧ (∀ c, ∃ b, Eventually (P b c)) ∧ Obstruction P := by
  exact ⟨fun _ _ _ _ h k => Nat.le_trans h k,
    fun c => ⟨c, 0, fun _ _ => Nat.le_refl _⟩,
    fun b => ⟨b+1, fun N => ⟨N, Nat.le_refl _, Nat.not_succ_le_self b⟩⟩⟩

/-- The first argument of cost is the width. The second is the length. -/
def SizeTest (cost : Nat → Nat → Nat) : Test := fun b d n => cost d n ≤ (n + 1)^b

def Factored (cost : Nat → Nat → Nat) : Prop :=
  ∃ b, ∀ d, ∃ k, ∀ n, cost d n ≤ k * (n + 1)^b

private theorem finite_bound (f : Nat → Nat) (N : Nat) :
    ∃ k, ∀ n < N, f n ≤ k := by
  induction N with
  | zero => exact ⟨0, fun _ h => absurd h (Nat.not_lt_zero _)⟩
  | succ N ih =>
    obtain ⟨k, hk⟩ := ih
    refine ⟨max k (f N), ?_⟩
    intro n hn
    rcases Nat.lt_or_ge n N with h | h
    · exact Nat.le_trans (hk n h) (Nat.le_max_left _ _)
    · have e : n = N := by omega
      exact e.symm ▸ Nat.le_max_right k (f N)

theorem factored_iff_common (cost : Nat → Nat → Nat) :
    Factored cost ↔ Common (SizeTest cost) := by
  constructor
  · rintro ⟨b, hb⟩
    refine ⟨b+1, fun d => ?_⟩
    obtain ⟨k, hk⟩ := hb d
    refine ⟨k, fun n hn => ?_⟩
    unfold SizeTest
    rw [Nat.pow_succ, Nat.mul_comm _ (n + 1)]
    exact Nat.le_trans (hk n) (Nat.mul_le_mul_right _ (Nat.le_succ_of_le hn))
  · rintro ⟨b, hb⟩
    refine ⟨b, fun d => ?_⟩
    obtain ⟨N, hN⟩ := hb d
    obtain ⟨k, hk⟩ := finite_bound (cost d) N
    refine ⟨k+1, fun n => ?_⟩
    rcases Nat.lt_or_ge n N with h | h
    · exact Nat.le_trans (Nat.le_succ_of_le (hk n h))
        (Nat.le_mul_of_pos_right _ (Nat.pow_pos (Nat.succ_pos _)))
    · exact Nat.le_trans (hN n h) (Nat.le_mul_of_pos_left _ (Nat.succ_pos _))

theorem factored_iff_moving {cost : Nat → Nat → Nat} {cap : Nat → Nat}
    (mono : ∀ c d n, c ≤ d → cost c n ≤ cost d n) (grow : Grows cap) :
    Factored cost ↔ Moving (SizeTest cost) cap := by
  rw [factored_iff_common]
  exact common_iff_moving (fun _ c d n le h => Nat.le_trans (mono c d n le) h) grow

#print axioms common_iff_moving
#print axioms obstruction_iff
#print axioms fixed_only
#print axioms factored_iff_common
#print axioms factored_iff_moving
end NegationDegree
