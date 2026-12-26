import Std

/- A single restriction shared by an entire finite ensemble.
   At stage i the first i blocks are still top. A failed threshold test
   pays at least h from the sum of the ranks by changing just one block.
   No averaging measure or circuit syntax is assumed by this lemma. -/
namespace OneBlock

variable {W : Type}

def put (c : Nat → W) (i : Nat) (w : W) : Nat → W :=
  fun j => if j = i then w else c j

def ready (good : W → Prop) (top : W) (k i : Nat) (c : Nat → W) :=
  (∀ j, j < k → good (c j)) ∧ (∀ j, j < i → c j = top)

theorem extract (good : W → Prop) (top : W) (valid : good top)
    (k h : Nat) (rank votes : (Nat → W) → Nat)
    (bounded : rank (fun _ => top) < k * h)
    (down : ∀ c i w, c i = top → rank (put c i w) ≤ rank c)
    (yes : ∀ c, (∀ j, j < k → good (c j)) → 7 * h ≤ votes c)
    (no : ∀ c j, j < k → ¬ good (c j) → votes c ≤ 5 * h) :
    ∃ i c, i < k ∧ ready good top k (i+1) c ∧ ∀ w,
      good w ↔ 2 * rank c + 5 * h < 2 * rank (put c i w) + votes (put c i w) := by
  classical
  apply Classical.byContradiction
  intro stuck
  have need (i : Nat) (ik : i ≤ k) (c : Nat → W) (ok : ready good top k i c) :
      i * h ≤ rank c := by
    induction i generalizing c with
    | zero => simp
    | succ j prev =>
      have paid : ∃ w, good w ∧ rank (put c j w) + h ≤ rank c := by
        apply Classical.byContradiction
        intro free
        apply stuck
        refine ⟨j, c, ik, ok, ?_⟩
        intro w
        constructor
        · intro gw
          have cost : ¬ rank (put c j w) + h ≤ rank c := fun p => free ⟨w, gw, p⟩
          have benefit : 7 * h ≤ votes (put c j w) := by
            apply yes
            intro l hl
            by_cases eq : l = j
            · simpa [put, eq] using gw
            · simpa [put, eq] using ok.1 l hl
          omega
        · intro win
          apply Classical.byContradiction
          intro bad
          have limit := no (put c j w) j ik (by simpa [put] using bad)
          have below := down c j w (ok.2 j (Nat.lt_succ_self _))
          omega
      obtain ⟨w, gw, pay⟩ := paid
      have next : ready good top k j (put c j w) := by
        constructor
        · intro l hl
          by_cases eq : l = j
          · simpa [put, eq] using gw
          · simpa [put, eq] using ok.1 l hl
        · intro l hl
          simpa [put, Nat.ne_of_lt hl] using ok.2 l (by omega)
      have := prev (by omega) _ next
      rw [Nat.succ_mul]
      omega
  exact Nat.not_le_of_lt bounded (need k (Nat.le_refl _) _
    ⟨fun _ _ => valid, fun _ _ => rfl⟩)

/-- Use exactly the odd cuts of the word formed by the NOT inputs and
    the output bit. Its contribution is the rank plus the answer. -/
theorem oddCut (r j : Nat) (y : Bool) :
    j < r + y.toNat ↔ 2*j + 1 ≤ 2*r + y.toNat := by
  cases y <;> simp <;> omega

/-- The factor six with 12h samples. The hypotheses bound their total
    rank on top and the number of yes votes on every configuration. -/
theorem six (good : W → Prop) (top : W) (valid : good top)
    (k h q : Nat) (pos : 0 < h) (rank votes : (Nat → W) → Nat)
    (cap : rank (fun _ => top) ≤ 12 * h * (2^q - 1))
    (down : ∀ c i w, c i = top → rank (put c i w) ≤ rank c)
    (yes : ∀ c, (∀ j, j < k → good (c j)) → 7 * h ≤ votes c)
    (no : ∀ c j, j < k → ¬ good (c j) → votes c ≤ 5 * h)
    (many : 6 * (2^q - 1) < k) :
    ∃ i c, i < k ∧ ready good top k (i+1) c ∧ ∀ w,
      good w ↔ rank c + 5 * h < rank (put c i w) + votes (put c i w) := by
  have bound : rank (fun _ => top) < k * (2*h) := by
    apply Nat.lt_of_le_of_lt cap
    rw [show 12 * h * (2^q - 1) = 6 * (2^q - 1) * (2*h) by
      rw [show (12 : Nat) = 6*2 by rfl]; ac_rfl]
    exact Nat.mul_lt_mul_of_pos_right many (by omega)
  obtain ⟨i, c, hi, hc, test⟩ := extract good top valid k (2*h) rank
    (fun x => 2 * votes x) bound down
    (fun x hx => by change _ ≤ 2 * votes x; have := yes x hx; omega)
    (fun x j hj hbad => by change 2 * votes x ≤ _; have := no x j hj hbad; omega)
  refine ⟨i, c, hi, hc, fun w => ?_⟩
  rw [test w]
  omega

#print axioms extract
#print axioms oddCut
#print axioms six
end OneBlock
