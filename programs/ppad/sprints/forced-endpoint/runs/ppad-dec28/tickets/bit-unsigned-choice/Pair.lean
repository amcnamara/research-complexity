import Views

/-! The switching test and the two independent prefix boundaries. -/
namespace PairReadout
open FourViews FourViews.Label

abbrev Word (m : ℕ) := Fin m → Bool

def stream {m : ℕ} (b : Word m) (a c : ℕ) : Word m :=
  fun i => decide ((if b i then c else a) = 1)

def obtains {m : ℕ} (b r : Word m) := r = b ∨ (fun i => !(r i)) = b

theorem switches {m : ℕ} (b : Word m) (a c : ℕ)
    (ha : a ≤ 1) (hc : c ≤ 1) (change : a ≠ c) :
    obtains b (stream b a c) := by
  rcases (show (a = 0 ∧ c = 1) ∨ (a = 1 ∧ c = 0) by omega) with ⟨rfl,rfl⟩|⟨rfl,rfl⟩
  · left
    funext i
    cases e : b i <;> simp [stream,e]
  · right
    funext i
    cases e : b i <;> simp [stream,e]

def Miss {m : ℕ} (b : Word m) (f : Table) (v : Block) :=
  ∀ s : Block, s.card ≤ 3 → s ∩ v ≠ s →
    ∀ i ∈ s ∩ v, ¬ obtains b (stream b (f s i) (f (s ∩ v) i))

theorem projection {m : ℕ} {b : Word m} {f : Table} {v : Block}
    (bits : ∀ s i, f s i ≤ 1) (fail : Miss b f v) : Projects f v := by
  intro s card i hi
  by_cases h : s ∩ v = s
  · rw [h]
  by_contra change
  exact fail s card h i hi (switches b _ _ (bits _ _) (bits _ _) change)

-- A weak pass need not be monotone as the correct prefix grows.
theorem transition {m : ℕ} {H : ℕ → Prop} (start : ¬ H 0) (last : H m) :
    ∃ k < m, ¬ H k ∧ H (k+1) := by
  classical
  induction m with
  | zero => exact False.elim (start last)
  | succ n ih =>
    by_cases h : H n
    · obtain ⟨k,hk,p⟩ := ih h
      exact ⟨k,by omega,p⟩
    · exact ⟨n,by omega,h,last⟩

-- An alleged short payload supplies the first field here. The second
-- field is the bit tried by the printed predicate, not advice.
theorem payload {Prefix Target : Type} (attempt : Prefix → Bool → Option Target)
    (correct : Target → Prefix × Bool) (truth : Target)
    (singleton : ∀ p b w, attempt p b = some w → w = truth)
    (next : attempt (correct truth).1 (correct truth).2 = some truth)
    (p : Prefix) (w : Target) :
    (∃ b, attempt p b = some w ∧ correct w = (p,b)) ↔
      p = (correct truth).1 ∧ w = truth := by
  constructor
  · rintro ⟨b,success,matchesPrefix⟩
    have val := singleton p b w success
    subst w
    exact ⟨by rw [matchesPrefix], rfl⟩
  · rintro ⟨rfl,rfl⟩
    exact ⟨_,next,by simp⟩

-- l and r mean that the weak pass returns the other member given
-- that many correct prefix bits. Left receives a prefix of y, right of x.
theorem cannotBothMiss {m : ℕ} (x y : Word m)
    (l r : ℕ → Prop) (table : ℕ → ℕ → Table)
    (exactRows : ∀ j < m, ∀ k < m, Exact (table j k))
    (bits : ∀ j < m, ∀ k < m, ∀ s i, table j k s i ≤ 1)
    (l0 : ¬ l 0) (lm : l m) (r0 : ¬ r 0) (rm : r m)
    (weakL : ∀ j < m, ∀ k < m, ¬ l k → Miss y (table j k) {P,X,Q,R})
    (weakR : ∀ j < m, ∀ k < m, ¬ r j → Miss x (table j k) {P,Q,R,Y})
    (outerL : ∀ j < m, ∀ k < m, l (k+1) → Miss y (table j k) {P,X})
    (outerR : ∀ j < m, ∀ k < m, r (j+1) → Miss x (table j k) {Q,Y}) :
    False := by
  obtain ⟨j,hj,rj,rj'⟩ := transition r0 rm
  obtain ⟨k,hk,lk,lk'⟩ := transition l0 lm
  have hb := bits j hj k hk
  exact clash (exactRows j hj k hk)
    (projection hb (outerL j hj k hk lk'))
    (projection hb (weakL j hj k hk lk))
    (projection hb (outerR j hj k hk rj'))
    (projection hb (weakR j hj k hk rj))

#print axioms switches
#print axioms projection
#print axioms transition
#print axioms payload
#print axioms cannotBothMiss
end PairReadout
