import Conflict

namespace Hidden
open CrossConflict
open Finset

variable {T A Z I V : Type} [DecidableEq Z]

/-- Guess an eligible endpoint, an index and a blank output trace.
Require that the trace does not inspect the inserted cell. -/
def corrected (pool : Finset Z) (eligible : A → Prop)
    (blank : T → Prop) (slots : T → Finset Z) (hit : A → Z → Prop) :=
  ∃ t u j, blank t ∧ eligible u ∧ j ∈ pool ∧ j ∉ slots t ∧ hit u j

/-- A hidden mandatory witness can be removed from a certified
default and its positive correction if the blank has an output. -/
theorem erase (pool : Finset Z) (a : ℕ) (v : Bool)
    (eligible : A → Prop) (blank : T → Prop)
    (val : T → Bool) (slots : T → Finset Z)
    (emit : A → Z → Bool → Prop) (hit : A → Z → Prop)
    (haveU : ∃ u, eligible u) (haveT : ∃ t, blank t)
    (room : a+a < pool.card) (size : ∀ t, blank t → (slots t).card ≤ a)
    (copy : ∀ t u j, blank t → eligible u → j ∈ pool → j ∉ slots t → emit u j (val t))
    (legal : ∀ u j, eligible u → j ∈ pool →
      ∃ d, (∀ c, emit u j c → c = d) ∧ (hit u j ↔ v ≠ d)) :
    ∃ d, (∀ t, blank t → val t = d) ∧
         (corrected pool eligible blank slots hit ↔ v ≠ d) := by
  obtain ⟨u, hu⟩ := haveU
  obtain ⟨s, hs⟩ := haveT
  have unique (t) (ht : blank t) : val t = val s := by
    obtain ⟨j,hj,nt,ns⟩ := spare pool (slots t) (slots s) a a (size t ht) (size s hs) room
    obtain ⟨d,same,_⟩ := legal u j hu hj
    exact (same _ (copy t u j ht hu hj nt)).trans (same _ (copy s u j hs hu hj ns)).symm
  refine ⟨val s, unique, ?_⟩
  constructor
  · rintro ⟨t,w,j,ht,hw,hj,nt,h⟩
    obtain ⟨d,same,flip⟩ := legal w j hw hj
    exact ((unique t ht).symm.trans (same _ (copy t w j ht hw hj nt))).symm ▸ flip.mp h
  · intro ne
    obtain ⟨j,hj,ns,_⟩ := spare pool (slots s) (slots s) a a (size s hs) (size s hs) room
    obtain ⟨d,same,flip⟩ := legal u j hu hj
    refine ⟨s,u,j,hs,hu,hj,ns,flip.mpr ?_⟩
    rwa [← same _ (copy s u j hs hu hj ns)]

#print axioms erase

/-- On a blank control, a trace with the wrong bit would require
a positive correction after inserting the selector. Inserting a
second entry prescribing the trace bit makes that positive illegal. -/
theorem force (X Y xs ys : Finset Z) (q : ℕ) (out d : Bool)
    (wideX : xs.card < X.card) (wideJ : ys.card+q < Y.card)
    (emit : Z → Option (Bool × Z) → Bool → Prop)
    (hit : Z → Option (Bool × Z) → Prop)
    (valid : ∀ l, l ∈ X → ∀ mark : Option (Bool × Z),
      (match mark with | none => True | some (_,j) => j ∈ Y) →
      ∃ b, (∀ c, emit l mark c → c = b) ∧
        (hit l mark ↔ (mark.map Prod.fst).getD out ≠ b))
    (copy : ∀ l, l ∉ xs → ∀ mark : Option (Bool × Z),
      (match mark with | none => True | some (_,j) => j ∉ ys) →
      emit l mark d)
    (keep : ∀ l, l ∈ X → hit l none →
      ∃ F : Finset Z, F.card ≤ q ∧ ∀ z j, j ∉ F → hit l (some (z,j))) :
    d = out := by
  by_contra ne
  obtain ⟨l,hl,lx⟩ := exists_mem_not_mem_of_card_lt_card wideX
  obtain ⟨b,uniq,h⟩ := valid l hl none trivial
  have db := uniq _ (copy l lx none trivial)
  have pos : hit l none := h.mpr (show out ≠ b from db ▸ Ne.symm ne)
  obtain ⟨F,hF,rep⟩ := keep l hl pos
  obtain ⟨j,hj,ny,nf⟩ := spare Y ys F _ q le_rfl hF wideJ
  obtain ⟨b',uniq',h'⟩ := valid l hl (some (d,j)) hj
  exact (h'.mp (rep d j nf)) (uniq' _ (copy l lx (some (d,j)) ny))

#print axioms force

/-- Endpoint selection only enters through seed. It may depend on
the whole table. Fix the same seed on that table for every Y mark.
The argument needs no identification of that seed by a blank trace. -/
theorem tree [DecidableEq I]
    (P : (I → V) → Prop) (out d : (I → V) → Bool) (seed : (I → V) → A)
    (X Y : Finset Z) (r a s q : ℕ)
    (wideX : a+a < X.card) (wideY : s+s < Y.card) (wideJ : s+q < Y.card)
    (rows : (I → V) → Finset I) (xs ys : (I → V) → Finset Z)
    (rowBound : ∀ x, P x → (rows x).card ≤ r)
    (xBound : ∀ x, P x → (xs x).card ≤ a)
    (yBound : ∀ x, P x → (ys x).card ≤ s)
    (emit : (I → V) → A → Z → Option (Bool × Z) → Bool → Prop)
    (hit : (I → V) → A → Z → Option (Bool × Z) → Prop)
    (valid : ∀ x l, l ∈ X → ∀ mark : Option (Bool × Z),
      (match mark with | none => P x | some (_,j) => j ∈ Y) →
      ∃ b, (∀ c, emit x (seed x) l mark c → c = b) ∧
        (hit x (seed x) l mark ↔ (mark.map Prod.fst).getD (out x) ≠ b))
    (copy : ∀ x, P x → ∀ y, (∀ i ∈ rows x, y i = x i) →
      ∀ l, l ∉ xs x → ∀ mark : Option (Bool × Z),
      (match mark with | none => True | some (_,j) => j ∉ ys x) →
      emit y (seed y) l mark (d x))
    (keep : ∀ x l, P x → l ∈ X → hit x (seed x) l none →
      ∃ F : Finset Z, F.card ≤ q ∧
        ∀ z j, j ∉ F → hit x (seed x) l (some (z,j))) :
    Reads (fun x => x) out P (r*r) := by
  classical
  have forced (x) (px : P x) : d x = out x := by
    have xsmall := xBound x px
    have ysmall := yBound x px
    apply force X Y (xs x) (ys x) q _ _ (by omega) (by omega)
      (emit x (seed x)) (hit x (seed x)) _
      (copy x px x (fun _ _ => rfl)) (fun l h => keep x l px h)
    intro l hl mark h
    apply valid x l hl mark
    cases mark
    · exact px
    · exact h
  refine CrossConflict.product _ out r r P rows (fun x px _ => rowBound x px)
    (fun x px _ => rowBound x px) ?_
  intro x y px py hx hy
  by_contra no
  have agree : ∀ i ∈ rows x, i ∈ rows y → x i = y i := by
    intro i ix iy
    by_contra diff
    exact no ⟨i, ix, iy, diff⟩
  obtain ⟨v,vx,vy⟩ := paste x y _ _ agree
  obtain ⟨l,hl,lx,ly⟩ := spare X (xs x) (xs y) a a (xBound x px) (xBound y py) wideX
  obtain ⟨j,hj,jx,jy⟩ := spare Y (ys x) (ys y) s s (yBound x px) (yBound y py) wideY
  obtain ⟨b,uniq,_⟩ := valid v l hl (some (false,j)) hj
  have xb := uniq _ (copy x px v vx l lx (some (false,j)) jx)
  have yb := uniq _ (copy y py v vy l ly (some (false,j)) jy)
  rw [forced x px,hx] at xb
  rw [forced y py,hy] at yb
  exact Bool.false_ne_true (xb.trans yb.symm)

#print axioms tree
end Hidden
