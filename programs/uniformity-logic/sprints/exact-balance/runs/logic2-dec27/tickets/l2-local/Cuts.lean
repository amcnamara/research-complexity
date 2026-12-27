import Std

/- Arithmetic consequences of exact histogram composition.
   The hypotheses describe attainable (size, signed sum) pairs and,
   separately, the legality of joining equal cut records. -/
namespace LocalCuts

def NoProgression (S : Nat → Prop) :=
  ∀ n d, 0 < d → ¬∀ t : Nat, S (n + t*d)

def Gaps (S : Nat → Prop) :=
  ∀ d, 0 < d → ∃ N, ∀ n, N ≤ n → S n → ¬S (n+d)

variable {S : Nat → Prop}

theorem gapsExcludeProgression (g : Gaps S) : NoProgression S := by
  intro n d hd all
  obtain ⟨N,h⟩ := g d hd
  have e : N ≤ N*d := by simpa using Nat.mul_le_mul_left N hd
  apply h (n + N*d) (by omega) (all N)
  simpa only [Nat.succ_mul, Nat.add_assoc] using all (N+1)

structure Weights (S : Nat → Prop) (i K : Nat) where
  ok : Nat → Int → Prop
  empty : ok 0 0
  sum : ∀ {a b x y}, ok a x → ok b y → ok (a+b) (x+y)
  hit : ∀ {a}, K ≤ a → ok a i → S (a+i)

namespace Weights

variable {i K : Nat} (W : Weights S i K)

theorem copies {a x} (h : W.ok a x) (t : Nat) : W.ok (t*a) ((t : Int)*x) := by
  induction t with
  | zero => simpa using W.empty
  | succ t ih =>
    rw [Nat.succ_mul, Int.natCast_succ, Int.add_mul, Int.one_mul]
    exact W.sum ih h

theorem noZero (ap : NoProgression S) {m} (big : K ≤ m) (base : W.ok m i)
    {a} (pos : 0 < a) (z : W.ok a 0) : False := by
  apply ap (m+i) a pos
  intro t
  have u := W.sum base (W.copies z t)
  simp only [Int.mul_zero, Int.add_zero] at u
  have v := W.hit (by omega : K ≤ m+t*a) u
  rwa [show m+i+t*a = m+t*a+i by omega]

theorem positive (ap : NoProgression S) (hi : 0 < i)
    {m} (big : K ≤ m) (base : W.ok m i) {a x} (pos : 0 < a) (h : W.ok a x) :
    0 < x := by
  apply Classical.byContradiction
  intro bad
  let d := (-x).toNat
  have hd : (d : Int) = -x := by unfold d; omega
  have z := W.sum (W.copies h i) (W.copies base d)
  rw [hd, Int.neg_mul, Int.mul_comm x, show (i : Int)*x + -((i : Int)*x) = 0 by omega] at z
  have hp := Nat.mul_pos hi pos
  exact W.noZero ap big base (by omega : 0 < i*a + d*m) z

end Weights

/-- The same record permits arbitrary left/right pairs above a size cutoff.
    With diverging gaps, one of the two size sets is bounded. -/
theorem singleRecord (g : Gaps S) (L R : Nat → Prop) (i K : Nat)
    (paste : ∀ a b, L a → R b → K ≤ a+b → S (a+b+i)) :
    ∃ C, (∀ a, L a → a ≤ C) ∨ (∀ b, R b → b ≤ C) := by
  by_cases two : ∃ a a', L a ∧ L a' ∧ a < a'
  · obtain ⟨a,a',ha,ha',lt⟩ := two
    obtain ⟨N,h⟩ := g (a'-a) (by omega)
    refine ⟨K+N,Or.inr ?_⟩
    intro b hb
    apply Classical.byContradiction
    intro huge
    have p := paste a b ha hb (by omega)
    have p' := paste a' b ha' hb (by omega)
    have no := h _ (by omega : N ≤ a+b+i) p
    rw [show a+b+i+(a'-a) = a'+b+i by omega] at no
    exact no p'
  by_cases any : ∃ a, L a
  · obtain ⟨a,ha⟩ := any
    exact ⟨a,Or.inl (fun a' h => Nat.le_of_not_lt (fun lt => two ⟨a,a',ha,h,lt⟩))⟩
  exact ⟨0,Or.inl (fun a ha => False.elim (any ⟨a,ha⟩))⟩

theorem finiteRecords {T : Type} (g : Gaps S) (L R : T → Nat → Prop) (i K : Nat)
    (keys : List T)
    (paste : ∀ t ∈ keys, ∀ a b, L t a → R t b → K ≤ a+b → S (a+b+i)) :
    ∃ C, ∀ t ∈ keys, ∀ a b, L t a → R t b → min a b ≤ C := by
  induction keys with
  | nil => exact ⟨0, by simp⟩
  | cons t ts ih =>
    obtain ⟨C,h⟩ := singleRecord g (L t) (R t) i K (paste t (by simp))
    obtain ⟨D,j⟩ := ih (fun s hs => paste s (by simp [hs]))
    refine ⟨max C D, ?_⟩
    intro s hs a b ha hb
    rcases List.mem_cons.mp hs with e|mem
    · subst s
      rcases h with l|r
      · have := l a ha
        omega
      have := r b hb
      omega
    have := j s mem a b ha hb
    omega

#print axioms gapsExcludeProgression
#print axioms Weights.positive
#print axioms finiteRecords
end LocalCuts
