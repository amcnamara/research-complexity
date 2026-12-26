import Std

/-!
Prime preservation for the probe step of (9). Use the point-witness
characterization of a prime. In finite families, a member is prime iff
some point lies in no strictly smaller member. Decomposition by primes
is given explicitly as a hypothesis.
-/

namespace Probe

abbrev Col (P : Type) := P → Prop
abbrev Family (P : Type) := Col P → Prop
variable {P Q R : Type}

def included (A B : Col P) := ∀ p, A p → B p
def prime (F : Family P) (A : Col P) := F A ∧
  ∃ p, A p ∧ ∀ B, F B → B p → included B A → included A B
def decomposes (F : Family P) :=
  ∀ A, F A → ∀ p, A p → ∃ B, prime F B ∧ B p ∧ included B A

theorem restore (F G : Family P) (parts : decomposes F)
    (old : ∀ C, G C → F C) (taps : ∀ C, prime F C → G C) (C : Col P) :
    prime G C ↔ prime F C := by
  constructor
  · rintro ⟨new, p, hp, minimal⟩
    obtain ⟨D, hd, hit, le⟩ := parts C (old C new) p hp
    have back := minimal D (taps D hd) hit le
    have e : C = D := funext fun i => propext ⟨back i, le i⟩
    rw [e]
    exact hd
  · intro h
    obtain ⟨p, hp, minimal⟩ := h.2
    exact ⟨taps C h, p, hp, fun D hD => minimal D (old D hD)⟩

def pull (f : Q → P) (A : Col P) : Col Q := fun x => A (f x)

-- In particular no surjectivity is needed to bound prime rows
-- when some old contexts no longer occur.
theorem row_bound (F : Family P) (G : Family Q) (f : Q → P)
    (parts : decomposes F) (rows : ∀ A, F A → G (pull f A))
    (lift : ∀ B, G B → ∃ A, F A ∧ B = pull f A) (B : Col Q)
    (h : prime G B) : ∃ D, prime F D ∧ B = pull f D := by
  obtain ⟨g, p, hp, minimal⟩ := h
  obtain ⟨A, ha, rfl⟩ := lift B g
  obtain ⟨D, hd, hit, le⟩ := parts A ha (f p) hp
  have sub : included (pull f D) (pull f A) := fun i => le (f i)
  have back := minimal (pull f D) (rows D hd.1) hit sub
  exact ⟨D, hd, funext fun i => propext ⟨back i, sub i⟩⟩

-- Forgetting the added attachments is onto. Thus required old primes
-- also remain prime at the chain nodes.
theorem chain (F : Family P) (G : Family Q) (f : Q → P)
    (onto : ∀ p, ∃ q, f q = p)
    (lift : ∀ B, G B → ∃ A, F A ∧ B = pull f A) (A : Col P)
    (h : prime F A) (tap : G (pull f A)) : prime G (pull f A) := by
  obtain ⟨p, hp, minimal⟩ := h.2
  obtain ⟨q, rfl⟩ := onto p
  refine ⟨tap, q, hp, ?_⟩
  intro B hb hq le
  obtain ⟨C, hc, rfl⟩ := lift B hb
  have inside : included C A := by
    intro p
    obtain ⟨j, rfl⟩ := onto p
    exact le j
  exact fun i => minimal C hc hq inside (f i)

-- The two substitutions used in an AND with row representatives.
theorem replaceRows (K : P → Q → Prop) (l l' : P) (r r' : Q)
    (left : ∀ v, K l v → K l' v) (right : ∀ u, K u r → K u r') :
    K l r → K l' r' := fun h => right l' (left r h)

-- For completeness at b=0, use a row representative only
-- after fixing the opposite proof which avoids K.
theorem row_reply (A : P → Q → Prop) (actual : P → Prop)
    (rep : R → P) (marked : R → Prop) (avoids : Q → Prop) (reply : R → Prop)
    (rows : ∀ q, (∃ p, actual p ∧ A p q) → ∃ i, marked i ∧ A (rep i) q)
    (answers : ∀ i q, avoids q → A (rep i) q → reply i)
    (p : P) (q : Q) (en : actual p) (safe : avoids q) (ok : A p q) :
    ∃ i, marked i ∧ reply i := by
  obtain ⟨i, hi, good⟩ := rows q ⟨p, en, ok⟩
  exact ⟨i, hi, answers i q safe good⟩

#print axioms restore
#print axioms row_bound
#print axioms chain
#print axioms replaceRows
#print axioms row_reply

end Probe
