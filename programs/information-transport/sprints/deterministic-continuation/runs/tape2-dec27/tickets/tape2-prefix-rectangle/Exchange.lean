import Std

/- A joint record promises one edited prefix per attainable pattern,
with all its stopped columns. Erase entire YES projections before
choosing prefixes. No independence of the observations is assumed. -/
namespace PrefixRectangle

variable {Pat Row EndCol : Type}

theorem subtractCatalogue [DecidableEq Pat] (forbidden pool : List Pat)
    (distinct : pool.Nodup) :
    ∃ keep : List Pat, keep.Sublist pool ∧ keep.Nodup ∧
      pool.length ≤ keep.length + forbidden.length ∧
      ∀ z ∈ keep, z ∉ forbidden := by
  induction forbidden generalizing pool with
  | nil => exact ⟨pool, .refl _, distinct, by simp, by simp⟩
  | cons x xs ih =>
    obtain ⟨keep, part, unique, size, safe⟩ :=
      ih (pool.erase x) (distinct.erase x)
    refine ⟨keep, part.trans List.erase_sublist, unique, ?_, ?_⟩
    · rw [List.length_cons]
      rw [List.length_erase] at size
      split at size <;> omega
    · intro z hz bad
      rcases List.mem_cons.mp bad with eq | old
      · subst z
        exact distinct.not_mem_erase (part.subset hz)
      · exact safe z hz old

/-- The list of columns can be any subset of all possible endings.
A replay reaching a terminal reference observation would accept. A
nonterminal observation pays its matched amount on each actual run. -/
theorem joint [DecidableEq Pat] (yes : List (Row × EndCol))
    (pin : Row → Pat) (allowed : Row → Prop) (chosen : EndCol → Prop)
    (price : Row → EndCol → Nat) (target : EndCol → Nat)
    (paid : EndCol → Nat) (terminal : EndCol → Prop)
    (pool : List Pat) (distinct : pool.Nodup)
    (stop : ∀ t, chosen t → terminal t ∨ target t ≤ paid t)
    (replay : ∀ z ∈ pool, ∃ u, pin u = z ∧ allowed u ∧
      ∀ t, chosen t → paid t ≤ price u t ∧ (terminal t → (u, t) ∈ yes)) :
    ∃ good : List Pat, good.Nodup ∧ pool.length ≤ good.length + yes.length ∧
      ∀ z ∈ good, ∃ u, pin u = z ∧ allowed u ∧
        (∀ v, pin v = z → ∀ t, (v, t) ∉ yes) ∧
        (∀ t, chosen t → ¬terminal t ∧ target t ≤ price u t) := by
  obtain ⟨good, part, uniq, count, avoids⟩ :=
    subtractCatalogue (yes.map (fun p => pin p.1)) pool distinct
  rw [List.length_map] at count
  refine ⟨good, uniq, count, ?_⟩
  intro z hz
  obtain ⟨u, eq, eligible, run⟩ := replay z (part.subset hz)
  have negative : ∀ v, pin v = z → ∀ t, (v, t) ∉ yes := by
    intro v hv t hy
    exact avoids z hz (List.mem_map.mpr ⟨(v,t), hy, hv⟩)
  refine ⟨u, eq, eligible, negative, ?_⟩
  intro t ht
  obtain ⟨cost, accepts⟩ := run t ht
  have continues : ¬terminal t := fun endNow => negative u eq t (accepts endNow)
  exact ⟨continues, Nat.le_trans ((stop t ht).resolve_left continues) cost⟩

/-- On a uniform grid, the suffix indexed by a block's residue
tests the entire block. Different observer edges can work per column. -/
theorem routed {Symbol : Type} (K : Nat) (hk : 0 < K)
    (idx : EndCol → Fin K) (covers : ∀ i, ∃ t, idx t = i)
    (left right : Nat → Symbol)
    (seen : EndCol → Nat → Prop)
    (observable : ∀ t b, b % K = (idx t).val → seen t b)
    (matched : ∀ t b, seen t b → left b = right b) :
    left = right := by
  funext b
  obtain ⟨t, ht⟩ := covers ⟨b % K, Nat.mod_lt b hk⟩
  exact matched t b (observable t b (by rw [ht]))

/-- The price of records and the amount of consumed input are different
resources. After removing flagged final owners, long records and oversized
supports, at least half of the original groups still satisfy all tests. -/
theorem survivors (g h n cost lost long large keep : Nat)
    (pos : 0 < h) (input : 0 < n)
    (partition : g = lost + long + large + keep)
    (rare : 8 * lost ≤ g) (bits : 16 * cost ≤ g * h)
    (expensive : long * h ≤ 4 * cost)
    (supports : 8 * large * n ≤ g * n) :
    g ≤ 2 * keep := by
  have total : 4 * long * h ≤ g * h := by
    rw [Nat.mul_assoc]
    omega
  have few := Nat.le_of_mul_le_mul_right total pos
  have short := Nat.le_of_mul_le_mul_right supports input
  omega

#print axioms survivors
#print axioms subtractCatalogue
#print axioms joint
#print axioms routed

end PrefixRectangle
