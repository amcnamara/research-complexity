import Std

/- Exact recovery from a lower estimate of an invariant integer score.
   The supplied two-input-list expression need only work on consistent
   literals. There is no correctness condition on other inputs. -/
namespace RankRepair

variable {I : Type}

def patch (cut error estimate : Nat) (off : I → Nat)
    (dual : (I → Prop) → (I → Prop) → Prop) (x : I → Prop) : Prop :=
  cut ≤ estimate ∨ (cut ≤ estimate + error ∧ dual x (fun i => cut ≤ off i + error))

theorem recover (cut error estimate target : Nat) (off : I → Nat)
    (dual : (I → Prop) → (I → Prop) → Prop) (x : I → Prop)
    (bracket : estimate ≤ target ∧ target ≤ estimate + error)
    (nochange : ∀ i, ¬ x i → off i = estimate)
    (drop : ∀ i, x i → off i + error ≤ estimate)
    (consistent : dual x (fun i => ¬ x i) ↔ cut ≤ target) :
    patch cut error estimate off dual x ↔ cut ≤ target := by
  unfold patch
  by_cases low : cut ≤ estimate
  · exact iff_of_true (.inl low) (Nat.le_trans low bracket.1)
  by_cases near : cut ≤ estimate + error
  · have eq : (fun i => cut ≤ off i + error) = (fun i => ¬ x i) := by
      funext i
      apply propext
      constructor
      · exact fun h yes => low (Nat.le_trans h (drop i yes))
      · intro no
        rw [nochange i no]
        exact near
    rw [eq, consistent]
    simp [near, low]
  · have missed : ¬cut ≤ target := fun yes => near (Nat.le_trans yes bracket.2)
    simp [low, near, missed]

/-- Integer scaling leaves exactly K available ranks. -/
theorem fits (K n weight step total : Nat) (hK : 0 < K) (pos : 0 < step)
    (hw : weight ≤ n) (ht : total ≤ (K - 1) * ((n + 1) * step)) :
    (total + weight * step) / ((n + 1) * step) < K := by
  let t := (n+1) * step
  have htpos : 0 < t := Nat.mul_pos (by omega) pos
  have hweight : weight * step < t := Nat.mul_lt_mul_of_pos_right (by omega) pos
  have hsplit : K * t = (K-1) * t + t := by
    rw [← Nat.succ_mul, show (K - 1).succ = K by omega]
  exact (Nat.div_lt_iff_lt_mul htpos).mpr (hsplit.symm ▸
    Nat.add_lt_add_of_le_of_lt ht hweight)

/-- One common maximum m. The odd cut is the corresponding comparison
    after the same shift t*f at every point of the orbit. -/
theorem both (j t m f : Nat) (ht : 0 < t) (hf : f ≤ 1) :
    (2*j ≤ 2*(m/t)+f ↔ j*t ≤ m) ∧
    (2*j+1 ≤ 2*(m/t)+f ↔ (j+1)*t ≤ m + f*t) := by
  rw [← Nat.le_div_iff_mul_le ht, ← Nat.le_div_iff_mul_le ht,
    Nat.add_mul_div_right m f ht]
  omega

/-- Reindexing the orbit preserves the maximum even with ties. -/
theorem reindex {G : Type} (g : G → G → G)
    (onto : ∀ a b, ∃ c, g c a = b) (f : G → Nat) (a : G)
    (m r : Nat) (hm : ∀ b, f b ≤ m) (hr : ∀ b, f (g b a) ≤ r)
    (pm : ∃ b, f b = m) (pr : ∃ b, f (g b a) = r) : m = r := by
  obtain ⟨b,hb⟩ := pm
  obtain ⟨c,hc⟩ := onto a b
  obtain ⟨d,hd⟩ := pr
  exact Nat.le_antisymm (hb ▸ (hc ▸ hr c : f b ≤ r)) (hd ▸ hm (g d a))

#print axioms recover
#print axioms fits
#print axioms both
#print axioms reindex
end RankRepair
